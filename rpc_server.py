#rmpc server
from xmlrpc.server import SimpleXMLRPCServer

clients = []

def join(name):
    clients.append(name)
    return f"{name} joined"

def send(name, message):
    return [f"{name}: {message}"]  # returned to the caller

server = SimpleXMLRPCServer(("0.0.0.0", 8000), allow_none=True)
server.register_function(join)
server.register_function(send)
server.serve_forever()