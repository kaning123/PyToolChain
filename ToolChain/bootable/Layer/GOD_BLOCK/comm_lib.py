import multiprocessing
import argparse
import os
import sys
import subprocess
import time
Queue = multiprocessing.Queue
Pipe = multiprocessing.Pipe

class MyQueue:
    def __init__(self,name):
        self.name = name
        self._a2b = Queue()
        self._b2a = Queue()

    def send(self, obj, direction='a2b'):
        q = self._a2b if direction == 'a2b' else self._b2a
        q.put(obj)

    def recv(self, direction='b2a'):
        q = self._a2b if direction == 'b2a' else self._b2a
        return q.get()
    
class MyPipe:
    def __init__(self,name):
        self.name = name
        self.p = Pipe(duplex=True)

class subprocess_process:
    def __init__(self, cmd, strict : int = 1,name : str = 'noname'):
        self.cmd = cmd
        self.process = None
        self.strict = strict
        self.stdin = None
        self.stdout = None
        self.stderr = None
        self.returncode = None
        self.name = name
    def start(self):
        if not self.process:
            self.process = subprocess.Popen(self.cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.stdin = self.process.stdin
            self.stdout = self.process.stdout
            self.stderr = self.process.stderr
    def __str__(self):
        return f"subprocess_{self.name}_(cmd={self.cmd}, strict={self.strict})"
        
class multiprocessing_process:
    def __init__(self, target, args, kwargs, name : str = 'noname', strict : int = 1):
        self.target = target    
        self.args = args
        self.kwargs = kwargs
        self.process = None
        self.strict = strict
        self.returncode = None
        self.name = name
    def start(self):
        if not self.process:
            self.process = multiprocessing.Process(target=self.target, args=self.args)
        self.process.start()
    def create(self):
        if not self.process:
            self.process = multiprocessing.Process(target=self.target, args=self.args)
    def __str__(self):
        return f"multiprocessing_{self.name}_(target={self.target}, args={self.args}, kwargs={self.kwargs}, strict={self.strict})"
    
class BasicManager:
    def __init__(self,name):
        self.name = name
        self.any_dict = {}
        self.any_list = []
    def reg_dict(self, name, dict_obj):
        self.any_dict[name] = dict_obj
    def reg_list(self, name, list_obj):
        self.any_list.append((name, list_obj))
class ChannelManager:
    def __init__(self,name):
        self.name = name
        self.queues = {}
        self.pipes = {}

    def add_queue(self, name):
        q = MyQueue(name)
        self.queues[name] = q
        return q

    def add_pipe(self, name):
        p = MyPipe(name)
        self.pipes[name] = p
        return p
class ProcessManager:
    def __init__(self,name):
        self.name = name
        self.subprocess_supported_processes = {}
        self.multiprocessing_supported_processes = {}
    def add_subprocess_supported_process(self, name, process):
        self.subprocess_supported_processes[name] = process
    def add_multiprocessing_supported_process(self, name, process):
        self.multiprocessing_supported_processes[name] = process
class ThreadManager:
    def __init__(self,name):
        self.name = name
        self.thread_supported_processes = {}
    def add_thread_supported_process(self, name, process):
        self.thread_supported_processes[name] = process








