def markdown_to_blocks(text: str) -> list:
    if isinstance(text, str):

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
