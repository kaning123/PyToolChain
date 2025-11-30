# ToolChain 概览

该 ToolChain 目录用于构建、配置与在引导/运行环境中管理嵌套模块（BLOCK / GOD_BLOCK）。主要职责包括读取环境变量、解析配置、构建模块、处理消息收发格式，以及 GOD_BLOCK 的协调与通信、错误处理与测试。

## 目录与文件简述

- bootable/
  - ENV_VAR、env_var_CN.md、env_var_EN.md：环境变量说明与模板。
  - envreader.py：读取与解析运行时环境变量的脚本。
  - HEADER、INPUT、TOOLCHAINCFG：引导、输入与工具链配置相关静态文件或模板。
  - Branch/：可能用于分支管理或不同构建路径。
  - Layer/：分层模块实现，包含底层块与上层 GOD_BLOCK。
    - _internal.json、cfg.json、recv.json、send.json：层级配置与消息格式定义。
    - boot.py：层级启动/引导脚本。
    - BLOCK/：
      - block.py：单个 block 的实现与接口。
      - build.py：构建 block 的脚本。
      - cfg.json、recv.json、send.json：block 的配置与通信格式。
    - GOD_BLOCK/：
      - god_block.py：上层控制/管理逻辑。
      - build.py：构建 GOD_BLOCK 的脚本。
      - comm_lib.py：通信库，负责消息发送/接收。
      - errors.py：错误类型与处理逻辑。
      - cfgreader.py、cfgreader.md：配置读取器及文档。
      - cfg.json、recv.json、send.json：GOD_BLOCK 的配置与消息规范。
      - test.py：GOD_BLOCK 的测试或示例脚本。

