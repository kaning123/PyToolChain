#(ENV,GOD_BLOCK_ENV_VAR,GOD_BLOCK_RETURNS,CMDVAR,LOCK,local_query_pool,local_pipeline_pool)
__WHOAMI__ = "block"
_INTERNAL_CONNECTIONS = {}
def standby():
    global _INTERNAL_CONNECTIONS
    _INTERNAL_CONNECTIONS["GOD_BLOCK_ENV_VAR"]["standby"][__WHOAMI__] = True
def error(e):
    global _INTERNAL_CONNECTIONS
    _INTERNAL_CONNECTIONS["GOD_BLOCK_ENV_VAR"]["error"][__WHOAMI__] = e
def return_(data):
    for k,v in data.items():
        _INTERNAL_CONNECTIONS["GOD_BLOCK_RETURNS"][k] = v
def block_main(ENV:dict,recv_data):
    "block的主函数，用于与god_block交互,可编辑"
def main(ENV:dict,*recv_data):
    "block的主函数，用于与god_block交互,不可编辑"
    global _INTERNAL_CONNECTIONS
    _INTERNAL_CONNECTIONS["GOD_BLOCK_ENV_VAR"] = recv_data[0]
    _INTERNAL_CONNECTIONS["GOD_BLOCK_RETURNS"] = recv_data[1]
    _INTERNAL_CONNECTIONS["CMDVAR"] = recv_data[2]
    _INTERNAL_CONNECTIONS["LOCK"] = recv_data[3]
    _INTERNAL_CONNECTIONS["local_query_pool"] = recv_data[4]
    _INTERNAL_CONNECTIONS["local_pipeline_pool"] = recv_data[5]
    try:
        return_(block_main(ENV,recv_data))
    except Exception as e:
        error(e)

