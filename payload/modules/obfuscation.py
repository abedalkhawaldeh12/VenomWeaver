import base64

def encode_base64(data):
    return base64.b64encode(data)

def decode_base64(data):
    return base64.b64decode(data)

def obfuscate_string(s):
    # Simple obfuscation: encode to base64, then reverse the string
    encoded = base64.b64encode(s.encode()).decode()
    return encoded[::-1]

def deobfuscate_string(s):
    # Deobfuscate: reverse the string, then decode from base64
    reversed_s = s[::-1]
    decoded = base64.b64decode(reversed_s.encode()).decode()
    return decoded
