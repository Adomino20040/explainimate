def extract_code(response):

    if "```" not in response:
        return response.strip()

    # Split the response into parts using the triple backticks as the delimiter
    parts = response.split("```")

    # The code block is usually the second part (index 1)
    code_block = parts[1].strip()

    if code_block.startswith("python"):
        code_block = code_block[len("python"):]

    return code_block

