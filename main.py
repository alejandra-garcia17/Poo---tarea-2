from core.menu import Menu

from Blocks.block0.menu_block0 import block_0_menu
from Blocks.block1.menu_block1 import block_1_menu
from Blocks.block2.menu_block2 import block_2_menu
from Blocks.block3.menu_block3 import block_3_menu
from Blocks.block4.menu_block4 import block_4_menu
from Blocks.block5.menu_block5 import block_5_menu
from Blocks.block6.menu_block6 import block_6_menu
from Blocks.block7.menu_block7 import block_7_menu
from Blocks.block8.menu_block8 import block_8_menu
from Blocks.block9.menu_block9 import block_9_menu
from Blocks.block10.menu_block10 import block_10_menu
from Blocks.block11.menu_block11 import block_11_menu
from Blocks.block12.menu_block12 import block_12_menu
from Blocks.block13.menu_block13 import block_13_menu
from Blocks.block14.menu_block14 import block_14_menu
from Blocks.block15.menu_block15 import block_15_menu
from Blocks.block16.menu_block16 import block_16_menu
from Blocks.block17.menu_block17 import block_17_menu

options = [

    ("Block 0", block_0_menu),
    ("Block 1", block_1_menu),
    ("Block 2", block_2_menu),
    ("Block 3", block_3_menu),
    ("Block 4", block_4_menu),
    ("Block 5", block_5_menu),
    ("Block 6", block_6_menu),
    ("Block 7", block_7_menu),
    ("Block 8", block_8_menu),
    ("Block 9", block_9_menu),
    ("Block 10", block_10_menu),
    ("Block 11", block_11_menu),
    ("Block 12", block_12_menu),
    ("Block 13", block_13_menu),
    ("Block 14", block_14_menu),
    ("Block 15", block_15_menu),
    ("Block 16", block_16_menu),
    ("Block 17", block_17_menu),

    ("Exit", None)
]


menu = Menu(
    "MAIN MENU",
    options,
    30,
    5
)

menu.show()