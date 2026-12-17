import json
from config.validator import validate_config

def load_config(filename):
    with open(filename, "r") as f:
        content = f.read()

    cleaned_content = remove_comments(content)
    data = json.loads(cleaned_content)

    return validate_config(data)

def remove_comments(content):
    result = []
    i = 0
    in_string = False

    while i < len(content):
        # Handle strings
        if in_string:
            result.append(content[i])

            if content[i] == '\\':
                i += 1
                if i < len(content):
                    result.append(content[i])

            elif content[i] == '"':
                in_string = False

            i += 1

        elif content[i] == '"':
            in_string = True
            result.append(content[i])
            i += 1

        # Handle single-line comments
        elif content[i:i + 2] == '//':
            while i < len(content) and content[i] != '\n':
                i += 1

        # Handle multiline comments
        elif content[i:i + 2] == '/*':
            i += 2
            while i < len(content) and content[i:i + 2] != '*/':
                i += 1
            i += 2

        # Handle # single-line comments
        elif content[i] == '#':
            while i < len(content) and content[i] != '\n':
                i += 1

        else:
            result.append(content[i])
            i += 1

    return ''.join(result)