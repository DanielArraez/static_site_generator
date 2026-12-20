import unittest
from block_to_block_type import BlockType, block_to_block_type

class TestBlock_to_Block_type(unittest.TestCase):
    def test_eq(self):

        block1 = "# this is a heading1"
        self.assertEqual(block_to_block_type(block1), BlockType.HEADING)

        block2 = "###### this is a heading6"
        self.assertEqual(block_to_block_type(block2), BlockType.HEADING)

        block3 = "##this is a wrong heading2"
        self.assertEqual(block_to_block_type(block3), BlockType.PARAGRAPH)

        block4 = "####### this is not possible"
        self.assertEqual(block_to_block_type(block4), BlockType.PARAGRAPH)

        block5 = ["not valid due to list"]
        with self.assertRaises(ValueError):
            block_to_block_type(block5)

        block6 = ("""```
this is a block of 
print("code")          
          ```""")
        self.assertEqual(block_to_block_type(block6), BlockType.CODE)

        block6 = ("""```
this not is a block of 
print("code")          
                  
          """)
        self.assertEqual(block_to_block_type(block6), BlockType.PARAGRAPH)

        block7 = """1. line 1
2. line 2
3. line 3"""
        self.assertEqual(block_to_block_type(block7), BlockType.ORDERED_LIST)

        block8 = """1.hold the line
2.not valid ordered"""
        self.assertEqual(block_to_block_type(block8), BlockType.PARAGRAPH)

        block9 = """- this is soemthing
- unordered
- but valid"""
        self.assertEqual(block_to_block_type(block9), BlockType.UNORDERED_LIST)

        block10 = """-this is soemthing
--unordered
- but valid"""
        self.assertEqual(block_to_block_type(block10), BlockType.PARAGRAPH)

        block11 = """> this is soemthing
>unordered
> but valid"""
        self.assertEqual(block_to_block_type(block11), BlockType.QUOTE)

        block12 = """> this is soemthing
 unordered
> but valid"""
        self.assertEqual(block_to_block_type(block12), BlockType.PARAGRAPH)




    if __name__ == "__main__":
        unittest.main()