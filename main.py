from mcrcon import MCRcon
from PIL import Image
import mss
import mss.tools
import time
import mcschematic
import math
import time

# Setup stuff
SERVER_IP = "localhost"
RCON_PORT = 25575
RCON_PASSWORD = "mattress"
scale = 7
WIDTH = 16 * scale
HEIGHT = 9 * scale

with MCRcon(SERVER_IP, RCON_PASSWORD, port=RCON_PORT) as rcon:
    rcon.command("//world world")

# This I asked someone else to generate for me I think they just used AI lol.
BLOCK_COLORS = {
    # Wool
    "white_wool": (234, 236, 237),
    "light_gray_wool": (142, 142, 134),
    "gray_wool": (62, 68, 71),
    "black_wool": (21, 21, 26),

    "red_wool": (161, 39, 34),
    "orange_wool": (241, 118, 20),
    "yellow_wool": (249, 198, 40),
    "lime_wool": (112, 185, 25),
    "green_wool": (84, 109, 27),
    "cyan_wool": (21, 137, 145),
    "light_blue_wool": (58, 175, 218),
    "blue_wool": (53, 57, 157),
    "purple_wool": (121, 42, 172),
    "magenta_wool": (189, 68, 179),
    "pink_wool": (237, 141, 172),
    "brown_wool": (114, 71, 40),

    # Concrete (much better colors)
    "white_concrete": (207, 213, 214),
    "light_gray_concrete": (125, 125, 115),
    "gray_concrete": (54, 57, 61),
    "black_concrete": (8, 10, 15),

    "red_concrete": (142, 32, 32),
    "orange_concrete": (224, 97, 0),
    "yellow_concrete": (241, 175, 21),
    "lime_concrete": (94, 169, 24),
    "green_concrete": (73, 91, 36),
    "cyan_concrete": (21, 119, 136),
    "light_blue_concrete": (36, 137, 199),
    "blue_concrete": (44, 46, 143),
    "purple_concrete": (100, 31, 156),
    "magenta_concrete": (169, 48, 159),
    "pink_concrete": (214, 101, 143),
    "brown_concrete": (96, 60, 32),

    # Terracotta (muted colors)
    "white_terracotta": (209, 177, 161),
    "light_gray_terracotta": (135, 107, 98),
    "gray_terracotta": (57, 42, 35),
    "black_terracotta": (37, 23, 16),

    "red_terracotta": (143, 61, 46),
    "orange_terracotta": (161, 83, 37),
    "yellow_terracotta": (186, 133, 35),
    "lime_terracotta": (103, 117, 52),
    "green_terracotta": (76, 83, 42),
    "cyan_terracotta": (86, 91, 91),
    "light_blue_terracotta": (113, 108, 137),
    "blue_terracotta": (74, 60, 91),
    "purple_terracotta": (118, 70, 86),
    "magenta_terracotta": (150, 88, 108),
    "pink_terracotta": (162, 78, 79),
    "brown_terracotta": (77, 51, 36),

    # Natural blocks
    "oak_planks": (162, 130, 79),
    "spruce_planks": (114, 84, 48),
    "birch_planks": (196, 179, 120),
    "jungle_planks": (155, 107, 76),
    "acacia_planks": (168, 91, 50),
    "dark_oak_planks": (65, 43, 22),

    "stone": (125, 125, 125),
    "cobblestone": (100, 100, 100),
    "deepslate": (80, 80, 80),
    "dirt": (134, 96, 67),
    "grass_block": (127, 178, 56),
    "sand": (218, 210, 158),

    # Special colors
    "gold_block": (249, 236, 78),
    "iron_block": (220, 220, 220),
    "diamond_block": (97, 237, 228),
    "emerald_block": (54, 236, 137),
    "lapis_block": (38, 67, 137),
    "redstone_block": (180, 28, 28),
}

# RGB Variation Calculation
def color_distance(c1, c2):
    return math.sqrt(
        (c1[0] - c2[0]) ** 2 +
        (c1[1] - c2[1]) ** 2 +
        (c1[2] - c2[2]) ** 2
    )

# Gets the closest color to our pixel from a block
def color_to_block(color):
    closest = None
    closest_dist = float("inf")

    for block, rgb in BLOCK_COLORS.items():
        dist = color_distance(color, rgb)

        if dist < closest_dist:
            closest_dist = dist
            closest = block

    return closest
# Sets block in the schematic
def setblock(x,y,block,schem):
    schem.setBlock(  (x, -60, y), f"minecraft:{block}"  )
# Writes image to a schematic
def render_frame():
    schem = mcschematic.MCSchematic()
    pixels = image.getdata()
    count = 0
    for y in range(HEIGHT):
        for x in range(WIDTH):
            pix = image.getpixel((x,y))
            block = color_to_block(pix)
            setblock(-x,-y,block,schem)
        
    schem.save(r"C:\Users\fries\Downloads\minecraft server\plugins\FastAsyncWorldEdit\schematics", "frame", mcschematic.Version.JE_1_21_5)

while True:
    # Grabs a picture of the monitor
    with mss.mss() as sct:
        monitor = sct.monitors[1] 
        desktop_img = sct.grab(monitor)
    image = Image.frombytes(
        "RGB",
        desktop_img.size,
        desktop_img.rgb
    ).resize((WIDTH, HEIGHT))
    # Renders to the schematic
    render_frame()
    # Calls RCON commands to draw schematic.
    with MCRcon(SERVER_IP, RCON_PASSWORD, port=RCON_PORT) as rcon:
        rcon.command("//schem load frame.schem; //paste -o")
