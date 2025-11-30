import argparse
import os
import sys
import multiprocessing
import subprocess
import time

import comm_lib
import call_lib
import cfgreader

threadpool = comm_lib.ThreadManager('god_block_threadpool')
processpool = comm_lib.ProcessManager('god_block_processpool')
processcommpool = comm_lib.ChannelManager('god_block_processcommpool')

def start_subprocess(cmd ,return_process=False):
    p = comm_lib.subprocess_process(cmd)
    p.start()
    if return_process:
        return p
    return

def start_multiprocessing(target, args=(), kwargs={}, return_process=False):
    p = comm_lib.multiprocessing_process(target=target, args=args, kwargs=kwargs)
    p.start()
    if return_process:
        return p
    return

def block_parser(block_cfg:dict):
    '''return a block process object according to block_cfg'''
    # block_cfg is expected to contain at least:
    #  - name
    #  - process_type ("sp", "mp", "th")
    #  - DetailCfg with "pythonfile" (relative to layer/BLOCK directory)
    name = block_cfg.get('name')
    process_type = block_cfg.get('process_type')
    detail = block_cfg.get('DetailCfg', {})
    pythonfile = detail.get('pythonfile') or block_cfg.get('executable')
    if not pythonfile:
        raise ValueError(f"No pythonfile/executable specified for block '{name}'")

    # compute candidate script path (Layer root / block name / pythonfile)
    script_path = os.path.join(cfgreader.BLOCK_ROOT, name, pythonfile)

    # helper: thread wrapper
    class ThreadProcess:
        def __init__(self, module_path, name='noname'):
            self.module_path = module_path
            self.name = name
            self.thread = None

        def start(self):
            import threading
            def _run():
                try:
                    m = call_lib.read_module(self.module_path, do_reg=True)
                    # try calling main with no args; actual env/args are provided by caller
                    try:
                        m.main()
                    except TypeError:
                        # try calling with empty tuples if signature requires them
                        try:
                            m.main({}, {}, {})
                        except Exception:
                            # swallow to avoid thread crash during registration
                            pass
                except Exception as e:
                    # avoid crashing registration; print for visibility
                    print(f"ThreadProcess start error for {self.module_path}: {e}")

            self.thread = threading.Thread(target=_run, name=self.name)
            self.thread.start()

        def __str__(self):
            return f"thread_{self.name}_({self.module_path})"

    # create process descriptor according to requested type
    if process_type == 'sp':
        # subprocess: invoke a separate python interpreter
        cmd = [sys.executable, script_path]
        return comm_lib.subprocess_process(cmd, name=name)
    elif process_type == 'mp':
        # import the module now so the function object is picklable by multiprocessing on Windows
        module = call_lib.read_module(script_path, do_reg=True)
        target = getattr(module, 'main', None)
        if target is None:
            raise AttributeError(f"Module {script_path} has no callable 'main'")
        # args will be provided by the runtime launcher; register with empty args for now
        return comm_lib.multiprocessing_process(target=target, args=(), kwargs={}, name=name)
    elif process_type == 'th':
        return ThreadProcess(script_path, name=name)
    else:
        raise ValueError(f"Unsupported process_type '{process_type}' for block '{name}'")
def start_layer_process(layer_path):
    '''解析并启动 layer 进程'''
    # parse layer configs and register block process descriptors / channels
    cfgs = cfgreader.read_layer_cfgs(layer_path)
    recv, send, blocks, _internal = cfgreader.create(cfgs, block_parser)
    # return the parsed and registered information so caller can decide how/when to start
    return recv, send, blocks, _internal







