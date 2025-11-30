import os
import sys
import importlib.util

def read_module(module_path, do_reg:bool = False):
    '''从任意路径导入模块'''
    if not os.path.exists(module_path):
        raise FileNotFoundError(f"模块路径不存在: {module_path}")

    if not module_path.endswith('.py'):
        raise ValueError("仅支持 .py 文件")

    module_name = os.path.splitext(os.path.basename(module_path))[0]

    # 使用 importlib 动态导入
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载模块: {module_path}")

    module = importlib.util.module_from_spec(spec)
    if do_reg:
        sys.modules[module_name] = module  # 注册到 sys.modules
    spec.loader.exec_module(module)

    return module

def read_k_from_module(module_path,k, do_reg:bool = False):
    '''从任意路径导入模块并获取指定变量'''
    module = read_module(module_path, do_reg)
    if not hasattr(module, k):
        raise AttributeError(f"模块 '{module_path}' 中不存在属性 '{k}'")
    return getattr(module, k)