#rpc client
from xmlrpc.client import ServerProxy

rpc = ServerProxy("http://localhost:8000")
name = input("Name: ")
print(rpc.join(name))

while message := input("Message (Enter to quit): "):
    print(*rpc.send(name, message), sep="\n")