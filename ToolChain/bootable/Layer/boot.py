import asyncio
def boot(ENV):
    asyncio.create_subprocess_exec(ENV['PYTHON_EXE'], 