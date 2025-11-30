# cfgreader.py 功能说明

概述：
- 用于读取并解析 ToolChain 的 layer/block 配置文件（cfg.json、recv.json、send.json、_internal.json），并将 layer 中的结构信息与注册的 block 配置合并，产出用于启动和调度的完整块信息。

主要函数与行为：
- get_current_dir()  
  返回当前文件（cfgreader.py）所在目录的绝对路径。

- get_parent_dir(dir_name)  
  返回传入目录的父目录绝对路径。

- read_cfgs(layer_dir) -> tuple[dict, dict, dict, str]  
  从指定目录读取 cfg.json、recv.json、send.json，返回 (cfg, recv, send, layer_dir)。

- read_layer_cfgs(layer_dir) -> (cfg, recv, send, _internal, layer_dir)  
  调用 read_cfgs 并确保 cfg["type"] == "layer"，同时读取 _internal.json。若类型不符，抛出 TypeError。

- read_block_cfgs(block_dir) -> tuple  
  读取 block 目录下的 cfg.json/recv.json/send.json，确保 cfg["type"] == "block"，否则抛出 TypeError。

- read_multi_block_cfgs(multi_block_dir: list) -> list  
  接受一个包含多个注册块路径描述的列表（每项包含 "path"），返回每个 block 的配置元组列表。

- get_layer_files() -> tuple  
  获取 cfgreader.py 的父目录（即 layer 目录），并调用 read_layer_cfgs 返回 layer 的所有配置数据。

- merge_block_cfg(struct_cfg, block_cfg) -> dict  
  将 layer 的结构定义（struct_cfg）合并到对应名称的 block_cfg 中（主要添加 bind / 结构相关字段）。如果名称不匹配，抛出 ValueError。返回合并后的 block_cfg。

- parse_layer_cfgs(cfgs) -> (recv, send, full_block_info, _internal)  
  接受 read_layer_cfgs 的返回值，读取 reg_blocks 并对注册的 block 逐一读取配置、与 layer 中的 structures 合并，最终返回：
  - recv：layer 的 recv.json（slots 定义）
  - send：layer 的 send.json（signals 定义）
  - full_block_info：已合并的 block 配置列表（每项包含 DetailCfg、bind 等）
  - _internal：_internal.json 内容（pipelines / queues）

全局变量：
- BLOCK_ROOT：cfgreader.py 父目录的再上层（get_parent_dir(get_current_dir())），通常作为项目根路径使用。

错误/异常：
- 当类型检查失败（非 layer 或非 block）时，会抛出 TypeError。
- 当 merge_block_cfg 名称不一致时，会抛出 ValueError。

使用示例（伪代码）：
- layer_cfgs = get_layer_files()
- recv, send, full_block_info, _internal = parse_layer_cfgs(layer_cfgs)

注意：
- 该模块假定配置文件为合法 JSON 且具有预期字段（如 cfg["type"], cfg["reg_blocks"], cfg["structures"] 等）。
- 返回的数据结构直接用于 GOD_BLOCK 启动与进程构建逻辑（见 god_block.py）。