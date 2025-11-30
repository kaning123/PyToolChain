'''已废弃，请使用god_block_v2.py'''
import os
import json
import sys
import time
import argparse
from multiprocessing import Process, Queue, Pipe ,Manager ,Value ,Lock
import ast
from cfgreader import *
from errors import SlotUnavailableError
__GOD_BLOCK__ = True

slots_ : list[dict] = []
exitcode = 0
recv_ = None
send_ = None
full_block_info_ = None
_internal_ = None
queue_pool = {}
pipe_pool = {}
queue_name_pool = {}
pipe_name_pool = {}
singals_pool = {}
process_pool = {}
GOD_BLOCK_ENV_VAR = Manager().dict()
GOD_BLOCK_RETURNS = Manager().dict()
CMDVAR = None
ENV = None
LOCK = Lock()



def create_pipelines(name_list):
    for i in name_list:
        pass

def get_all_blocks_data():
    global recv_ , send_ , full_block_info_ , _internal_
    layer_cfgs = get_layer_files()
    recv, send, full_block_info, _internal = parse_layer_cfgs(layer_cfgs)
    recv_ = recv
    send_ = send
    full_block_info_ = full_block_info
    _internal_ = _internal
def await_for_blocks_standby(_await_time:float = 0.1):
    await_ = True
    while await_:
        time.sleep(_await_time)
        for k,v in GOD_BLOCK_ENV_VAR["blocks_standby"].items():
            if v == False:
                await_ = True
                break
            else:
                await_ = False
        if await_ == False:
            return
def await_for_blocks_end(_await_time:float = 0.1):
    await_ = True
    while await_:
        time.sleep(_await_time)
        for k,v in GOD_BLOCK_ENV_VAR["blocks_end"].items():
            if v == False:
                await_ = True
                break
            else:
                await_ = False
        if await_ == False:
            return

def find_slot(name):
    global slots_
    for i in slots_:
        if i["name"] == name:
            return True
    return False
def find_query(name):
    global queue_name_pool
    if name+"_from" in queue_name_pool and name+"_to" in queue_name_pool:
        return True
    return False
def find_pipeline(name):
    global pipe_name_pool
    if name+"_" in pipe_name_pool:
        return True
    return False
def _start(i):
    global slots_ , ENV ,GOD_BLOCK_ENV_VAR,GOD_BLOCK_RETURNS,CMDVAR,LOCK,process_pool
    print(i)
    slots = i["bind"]["slots"]
    singals = i["bind"]["singals"]
    internal_query = i["bind"]["internal_"]["query"]
    internal_pipeline = i["bind"]["internal_"]["pipeline"]
    local_query_pool = {}
    local_pipeline_pool = {}
    for j in internal_query:
        if not find_query(j):
            exec(f"{j}_from = Queue()")
            queue_pool[j] = (eval(f"{j}_from"),eval(f"{j}_to"))
            queue_name_pool[j+"_from"] = eval(f"{j}_from")
            queue_name_pool[j+"_to"] = eval(f"{j}_to")
            local_query_pool[j] = (eval(f"{j}_from"),eval(f"{j}_to"))
    for j in internal_pipeline:
        if not find_pipeline(j):
            exec(f"{j}_ = Pipe()")
            pipe_pool[j] = eval(f"{j}_")
            local_pipeline_pool[j] = eval(f"{j}_")

    for j in slots:
        if not find_slot(j):
            raise SlotUnavailableError(j)
    detailcfg = i["DetailCfg"]
    import_ = detailcfg["pythonfile"]
    sys.path.append(import_)
    a = __import__(import_)
    b = Process(target=a.main,args=(ENV,GOD_BLOCK_ENV_VAR,GOD_BLOCK_RETURNS,CMDVAR,LOCK,local_query_pool,local_pipeline_pool))
    process_pool[i["name"]] = b
    b.start()
    GOD_BLOCK_ENV_VAR["blocks_standby"][i["name"]] = False
    GOD_BLOCK_ENV_VAR["blocks_end"][i["name"]] = False

def start_block():
    global recv_ , send_ , full_block_info_ , _internal_
    if not recv_ or not send_ or not full_block_info_ or not _internal_:
        raise ValueError("Block data not ready")
    for i in full_block_info_:
        _start(i)
def send_signals():
    pass
def _cleanup():
    pass
    #editable
def cleanup():
    global process_pool
    for i in process_pool.values():
        i.terminate()
        i.join()
    _cleanup()
def _main():
    #editable
    pass
def block_end(): 
    global exitcode
    cleanup()
    sys.exit(exitcode)
def boot_layer(layer_dir):
    pass
def send_to():
    '''获取下一个Layer的位置启动并传入信号'''
    global recv_ , send_ , full_block_info_ , _internal_,ENV
    if not recv_ or not send_ or not full_block_info_ or not _internal_ or not ENV:
        raise ValueError("Block data not ready")
    if len(ENV["chain"]) == 1:
        return
    del ENV["chain"][0]
    next_layer = ENV["chain"][0]
    boot_layer(next_layer)

def main(ENV_:dict,singals:dict,cmdvar:dict):
    global ENV , CMDVAR ,SINGALS
    ENV = ENV_
    CMDVAR = cmdvar
    SINGALS = singals

    get_all_blocks_data()
    start_block()
    await_for_blocks_standby()
    _main()
    await_for_blocks_end()
    send_to()
    block_end()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--env', type=str, default=None, help='env info')
    parser.add_argument('--singals', type=str, default=None, help='singals info')
    parser.add_argument('--cmdvar', type=str, default=None, help='cmdvar info')
    args = parser.parse_args()
    main(ast.literal_eval(args.env),ast.literal_eval(args.singals),ast.literal_eval(args.cmdvar))