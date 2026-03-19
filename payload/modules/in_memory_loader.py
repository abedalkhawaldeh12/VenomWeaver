import base64
import zlib

def in_memory_execute(encoded_payload, decryption_key=None, decryption_algo=None):
    # If encryption is used, payload will be base64 encoded and potentially compressed
    decoded_payload = base64.b64decode(encoded_payload)

    if decryption_algo == "xor":
        # Assuming decryption_key is bytes
        from modules.encryption import xor_encrypt_decrypt
        decrypted_payload = xor_encrypt_decrypt(decoded_payload, decryption_key)
    elif decryption_algo == "aes":
        # Assuming decryption_key is bytes (16, 24, or 32 bytes for AES-128, AES-192, AES-256)
        from modules.encryption import aes_decrypt
        decrypted_payload = aes_decrypt(decoded_payload, decryption_key)
    else:
        decrypted_payload = decoded_payload

    # Attempt to decompress if zlib header is present (heuristic)
    try:
        if decrypted_payload[:2] == b'\x78\x9c': # Zlib header for compressed data
            decrypted_payload = zlib.decompress(decrypted_payload)
    except zlib.error:
        pass # Not compressed, or invalid zlib data

    # Execute the payload in memory
    exec(decrypted_payload.decode('utf-8'))

if __name__ == "__main__":
    # Example usage (for testing purposes, replace with actual encrypted payload)
    # This example assumes a simple, unencrypted payload for demonstration
    test_payload = b"import sys; print('Hello from in-memory payload!')"
    
    # Simulate encoding (without actual encryption for this basic test)
    encoded_test_payload = base64.b64encode(test_payload)
    
    print("Executing test payload in memory...")
    in_memory_execute(encoded_test_payload)

    # Example with XOR encryption (requires encryption.py to be in modules/)
    # from modules.encryption import xor_encrypt_decrypt, generate_random_key
    # key = generate_random_key(16)
    # encrypted_test_payload = xor_encrypt_decrypt(test_payload, key)
    # encoded_encrypted_payload = base64.b64encode(encrypted_test_payload)
    # print("\nExecuting XOR encrypted payload in memory...")
    # in_memory_execute(encoded_encrypted_payload, key, "xor")