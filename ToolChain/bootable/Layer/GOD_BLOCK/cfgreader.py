import os
import json
import comm_lib

CHANNEL_POOL = comm_lib.ChannelManager("GOD_BLOCK")
THREAD_POOL = comm_lib.ThreadManager("GOD_BLOCK")
PROCESS_POOL = comm_lib.ProcessManager("GOD_BLOCK")

def get_current_dir():
    return os.path.dirname(os.path.realpath(__file__))

def get_parent_dir(dir_name):
    return os.path.abspath(os.path.join(dir_name, os.pardir))

def read_cfgs(layer_dir) -> tuple[dict, dict, dict, str]:
    with open(os.path.join(layer_dir, 'cfg.json'), 'r') as f:
        a = json.load(f)
    with open(os.path.join(layer_dir, 'recv.json'), 'r') as f:
        b = json.load(f)
    with open(os.path.join(layer_dir, 'send.json'), 'r') as f:
        c = json.load(f)
    return a, b, c, layer_dir

def read_layer_cfgs(layer_dir):
    a = read_cfgs(layer_dir)
    if a[0]["type"] != "layer":
        raise TypeError("Not a layer directory")
    with open(os.path.join(layer_dir, '_internal.json'), 'r') as f:
        d = json.load(f)
    b = a[0]
    c = a[1]
    e = a[2]
    f = a[-1]
    return b, c, e, d, f
def read_block_cfgs(block_dir):
    a = read_cfgs(block_dir)
    if a[0]["type"] != "block":
        raise TypeError("Not a block directory")
    return a
def read_multi_block_cfgs(multi_block_dir:list):
    ret = []
    for i in multi_block_dir:
        ret.append(read_block_cfgs(i["path"]))
    return ret

def get_layer_files():
    a = get_current_dir()
    a = get_parent_dir(a)
    cfgs = read_layer_cfgs(a)
    return cfgs
def merge_block_cfg(struct_cfg,block_cfg):
    '''return :
{
    "name": "BLOCK",
    "version": "1.0.0",
    "description": "",
    "type" : ["python","block"],
    "process_type" : "sp",
    "DetailCfg" : {
        "pythonfile" : "block.py",
        "consoleinputdefault" : []
        },
    "bind" : {
                "slots": ["slot1","slot2"],
                "singals": ["signal1","signal2"],
                "internal_" : {
                    "query": ["query1","query2"],
                    "pipeline" : ["pipeline1","pipeline2"]
                }
            }
}'''
    if struct_cfg["name"] == block_cfg["name"]:
        for k,v in struct_cfg.items():
            block_cfg[k] = v
    else:
        raise ValueError("Block name not match")
    return block_cfg
def parse_layer_cfgs(cfgs):
    """
    解析 read_layer_cfgs 的返回值，完成以下任务:
      - 提取 layer cfg / recv / send / _internal
      - 读取 reg_blocks 中每个 block 的配置
      - 将 layer 中的 structures 与读取到的 block 配置合并，生成 full_block_info 列表
    返回:
      recv, send, full_block_info, _internal
    其中 full_block_info 为合并后的每个 block 的完整配置（含 bind / DetailCfg 等）
    """
    cfg = cfgs[0]
    recv = cfgs[1]
    send = cfgs[2]
    _internal = cfgs[3]
    reg_blocks = cfg['reg_blocks']
    layer_struct = cfg["structures"]
    block_info = read_multi_block_cfgs(reg_blocks)
    full_block_info = []
    for i in block_info:
        for j in layer_struct:
            try:
                j = merge_block_cfg(j,i)
                full_block_info.append(j)
            except ValueError:
                pass
    return recv, send, full_block_info, _internal
def create(cfgs,block_parser):
    '''
    根据 layer cfgs 创建通信通道和进程/线程管理器
    返回:
    recv, send, blocks, _internal'''
    global CHANNEL_POOL, THREAD_POOL, PROCESS_POOL
    recv, send, blocks, _internal = parse_layer_cfgs(cfgs)
    for block in blocks:
        if block["process_type"] == "sp":
            block_ = block_parser(block)
            PROCESS_POOL.add_subprocess_supported_process(block["name"], block_)
        elif block["process_type"] == "mp":
            block_ = block_parser(block)
            PROCESS_POOL.add_multiprocessing_supported_process(block["name"], block_)
        elif block["process_type"] == "th":
            block_ = block_parser(block)
            THREAD_POOL.add_thread_supported_process(block["name"], block_)
        else:
            raise ValueError("Unsupported process type")
        for slot in block["bind"]["internal_"]["pipeline"]:
            CHANNEL_POOL.add_pipe(f"{block['name']}_{slot}")
        for signal in block["bind"]["internal_"]["query"]:
            CHANNEL_POOL.add_queue(f"{block['name']}_{signal}")
    return recv, send, blocks, _internal
def flite_recv(recv,a:list):
    '''
    解析信号接收配置，返回简化版 recv 配置
    {
    "slots" : [
            {
                "name" : "slot1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "slot2",
                "type" : "pipline"
            },
            {
                "name" : "slot3",
                "type" : "query"
            }
        ]
    }
    '''
    _recv = a[0]['slots']
    ret = {"slots":[]}
    for i in _recv:
        i['value'] = recv[i['name']]
        ret['slots'].append(i)
    return ret
def flite_send(send,a:list):
    '''
    解析信号发送配置，返回简化版 send 配置
    {
        "singals" : [
            {
                "name" : "send1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "send2",
                "type" : "pipeline"
            },
            {
                "name" : "send3",
                "type" : "query"
            }
        ]
    }
    '''
    _send = a[1]['singals']
    ret = {"singals":[]}
    for i in _send:
        i['value'] = send[i['name']]
        ret['singals'].append(i)
    return ret


BLOCK_ROOT = get_parent_dir(get_current_dir())