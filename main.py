from mcrcon import MCRcon

SERVER_IP = "localhost" 
RCON_PORT = 25575
RCON_PASSWORD = "mattress"

def fill(x,y,z,block):
    response = rcon.command(f"fill {x} {y} {z} {x} {y} {z} {block}")
    print (response)
# Connect using a 'with' block to ensure the socket closes properly
with MCRcon(SERVER_IP, RCON_PASSWORD, port=RCON_PORT) as rcon:
    # Send a command (do not include the leading '/')
    fill(0,0,0,"stone")