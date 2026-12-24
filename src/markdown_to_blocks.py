def markdown_to_blocks(text: str) -> list:
    if isinstance(text, str):
#         return [block.strip() for block in text.split("\n\n") if block.strip() != ""]
#
#     else:
#         raise ValueError("Input needs to be a string")
#
#
# def markdown_to_blocks_code(text: str) -> list:
#     if isinstance(text, str):

        first_split = [text.split("```")[i] for i in range(len(text.split("```")))]

        for i in range(len(first_split)):
            if (i+1)%2==0:
                first_split[i] = "```"+first_split[i]+"```"

        mid_split =  [block.strip() for block in first_split if block.strip() != ""]

        last_split = []
        for line in mid_split:
            if line.startswith("```") and line.endswith("```"):
                last_split += [line]
            else:
                last_split += [line_block.strip() for line_block in line.split("\n\n") if line_block.strip() != ""]

        return last_split


    else:
        raise ValueError("Input needs to be a string")


md = """
```
this is a code block
with two lines together
```

paragraph

```
this is a code block
that reads:

def print():
    show on the screen something
    something
```
"""

# for i in range(len(markdown_to_blocks_code(md))):
#     print(i+1)
#     print(markdown_to_blocks_code(md)[i])
#     print("")

#
# print(markdown_to_blocks_code(md))
#
# print(markdown_to_blocks_code(md)[1]+"```")
#
# for i in range(len(markdown_to_blocks_code(md))):
#     if (i+1)%2 == 0 :
#         print(i)
#         print("divisible by 2")
#

md_two = """
Before the code

def f():
return "not bold"

After the code with _italic_
"""

print(markdown_to_blocks(md))