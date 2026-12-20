from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(md_block: str) -> BlockType:
    if isinstance(md_block, str):

        heading_hash = ("# ", "## ", "### ", "#### ", "##### ", "###### ")
        if md_block.startswith(heading_hash):
            return BlockType.HEADING
        elif md_block.startswith("```") and md_block.endswith("```"):
            return BlockType.CODE
        elif all([block.startswith(">") for block in md_block.split("\n")]):
            return BlockType.QUOTE
        elif all([block.startswith("- ") for block in md_block.split("\n")]):
            return BlockType.UNORDERED_LIST
        elif all([md_block.split("\n")[i].startswith(f"{i+1}. ") for i in range(len(md_block.split("\n")))]):
            return BlockType.ORDERED_LIST
        else:
            return BlockType.PARAGRAPH

    else:
        raise ValueError("Input needs to be a string")




#
# md = """1. line 1
#         2. line 2
#         3. line 3
#         """
#
# print(md.split("\n"))
#
#
# all([md_block.split("\n")[i].startswith(f"{i+1}. ") for i in range(len(md_block.split("\n")))]):
#
