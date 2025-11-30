def read_env(env_file) -> dict:
    with open(env_file, 'r') as f:
        lines = f.readlines()
    var = {}
    a = 0
    for line in lines:
        if line.startswith('$'):
            var_name, var_value = line[1:].split("#")[0].split('=')
            try:
                var[var_name.strip()] = open(var_value, 'r')
            except Exception as e:
                raise ValueError(f"Error reading line {a} while reading filelink variable {var_name}: {e}")
        elif line.startswith('@'):
            var_name, var_value = line[1:].split("#")[0].split('=')
            var[var_name.strip()] = var_value.strip()
        else:
            continue
        a += 1
    return var
def is_filelink(var_value):
    try:
        var_value.read()
        return True
    except:
        return False
def write_env(env_file, env_vars: dict):
    with open(env_file, 'w') as f:
        for var_name, var_value in env_vars.items():
            if isinstance(var_value, str):
                f.write(f"@{var_name}={var_value}\n")
            elif is_filelink(var_value):
                f.write(f"${var_name}={var_value.name}\n")
            else:
                raise ValueError(f"Invalid variable type for {var_name}: {type(var_value)}")
def update_env(env_file, env_vars: dict):
    a = read_env(env_file)
    a.update(env_vars)
    write_env(env_file, a)
if __name__ == '__main__':
    env_file = 'D:/Desktop/MidBox/ToolChain/bootable/ENV_VAR'
    env_vars = read_env(env_file)
    print(env_vars)