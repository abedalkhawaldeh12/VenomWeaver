import random
import string
import ast

def generate_random_name(length=8):
    """Generates a random variable or function name."""
    first_char = random.choice(string.ascii_letters)
    rest_chars = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length - 1))
    return first_char + rest_chars

def generate_junk_code(lines=3):
    """Generates random Python junk code."""
    junk = []
    for _ in range(lines):
        choice = random.randint(1, 4)
        var_name = generate_random_name(random.randint(6, 12))
        if choice == 1:
            # Simple math
            val1 = random.randint(1, 1000)
            val2 = random.randint(1, 1000)
            op = random.choice(['+', '-', '*', '/'])
            junk.append(f"{var_name} = {val1} {op} {val2}")
        elif choice == 2:
            # String manipulation
            s1 = generate_random_name(random.randint(5, 10))
            s2 = generate_random_name(random.randint(5, 10))
            junk.append(f"{var_name} = '{s1}' + '{s2}'")
        elif choice == 3:
            # List creation
            items = [str(random.randint(1, 100)) for _ in range(random.randint(2, 5))]
            junk.append(f"{var_name} = [{', '.join(items)}]")
        elif choice == 4:
            # Dummy function definition and call
            func_name = generate_random_name(random.randint(6, 12))
            arg_name = generate_random_name(5)
            junk.append(f"def {func_name}({arg_name}): return {arg_name} * 2")
            junk.append(f"{var_name} = {func_name}({random.randint(1, 10)})")
            
    return "\n".join(junk)

def inject_junk_code(source_code, intensity=0.3):
    """
    Injects junk code into the provided Python source code.
    Intensity: 0.0 to 1.0, determines how often junk code is injected.
    """
    try:
        # Validate that the source is valid Python
        ast.parse(source_code)
    except SyntaxError:
        return source_code # Return original if invalid
        
    lines = source_code.split('\n')
    obfuscated_lines = []
    
    for line in lines:
        obfuscated_lines.append(line)
        # Inject junk code after some lines, avoiding injecting inside strings/blocks if possible
        # Simple heuristic: inject if line is completely empty or seems to be a top-level statement
        # A more robust way uses AST, but this basic line-by-line injection is often sufficient
        # if we inject carefully. To be safe, we mainly inject junk code as top-level globals.
        
        stripped = line.strip()
        # Avoid injecting inside indentations to prevent syntax errors easily
        if not line.startswith(' ') and not line.startswith('\t') and len(stripped) > 0 and not stripped.endswith(':'):
            if random.random() < intensity:
                junk = generate_junk_code(random.randint(1, 3))
                obfuscated_lines.append(junk)
                
    final_code = "\n".join(obfuscated_lines)
    return final_code
