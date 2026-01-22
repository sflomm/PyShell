# Test CE
import subprocess
import socket
import shlex
import os


class Shell():
    def __init__(self):
        self.cwd = os.getcwd()
    
    def recv_command(self):
        while True: 
            command = str(input('Command: '))
            print(self.execute(command))

    def execute(self, command):
        command = shlex.split(command)

        if command[0] == 'cd':
            return(self.cd(command))
        elif command[0] == 'pwd':
            return(self.pwd())
        
        output = subprocess.check_output(command, shell=True, cwd=self.cwd)
        return output


    def cd(self, command):
        target_dir = command[1]
        self.cwd = os.path.abspath(os.path.join(self.cwd, target_dir))
        return str(self.cwd)

    def pwd(self):
        return str(self.cwd)
    
shell = Shell()
shell.recv_command()