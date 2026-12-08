import re
import pickle
import hashlib
from PIL import Image
from datetime import datetime

# define the rules for key 
key_pattern = re.compile(r"^[A-Za-b0-9]{4,16}$")

# define the rules for message
message_pattern = re.compile(r"^[\x20-\x7E]{1,1000}$")

lenght_bits = 32

# validate the key
def validate_key(key):
    # return true if the key matches the key pattern 
    return bool(key_pattern.fullmatch(key))

# validate the message
def validate_message(message):
    # return true if message matches the message pattern
    return bool(message_pattern.fullmatch(message))





# scrambling the data with key as XOR operation
def xor_with_key(data, key):
    """
    Scramble bytes by XOR-ing each byte with the key (key repeats).
    XOR is reversible: doing it twice with the same key gives the original.
    NOTE: This is simple obfuscation, not strong encryption.
    """
    key_bytes = key.encode("utf-8")
    return bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data))


# converting the bytes to bits ---> encoding part
def bytes_to_bits(data):
    """Convert bytes to a list of bits. Example: b'A' -> [0,1,0,0,0,0,0,1]"""
    bits = []
    for byte in data:
        for i in range(7, -1, -1):        # from the highest bit to the lowest
            bits.append((byte >> i) & 1)  # shift and keep just 1 bit
    return bits

# converting the bits to bytes ---> decoding part
def bits_to_bytes(bits):
    """Convert a list of bits back to bytes (8 bits per byte)."""
    result = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for bit in bits[i:i + 8]:
            byte = (byte << 1) | bit      # push the bit into the byte
        result.append(byte)
    return bytes(result)


# hash
def hash_key(key):
    """Return a SHA-256 hash of the key (stored in the profile instead of the key)."""
    return hashlib.sha256(key.encode("utf-8")).hexdigest()




# pickle function : save profile
def save_profile(path, profile):
    """Serialize the profile dictionary to a .pkl file."""
    with open(path, "wb") as f:       # "wb" = write binary
        pickle.dump(profile, f)

# pickle function : load profile
def load_profile(path):
    """Read the profile dictionary back from a .pkl file."""
    with open(path, "rb") as f:       # "rb" = read binary
        return pickle.load(f)
    # Security note: only load .pkl files you created yourself.
    # pickle can run code from untrusted files.



# ENCODE THE IMAGE
def encode_image(image_path, output_path, message, key, profile_path):
    
    # validate the key before moving forward
    if not validate_key(key):
        raise ValueError("wrong key provided")
    
    # validate the message before moving forward
    if not validate_message(message):
        raise ValueError("this message cant be proper to fit in the image")
    
    # open the image and force it to convert to RGB 
    img = Image.open(image_path).convert("RGB")
    
    # flatten the pixels into one list : [R,G,B,G,B,....]
    pixels = list(img.getdata())
    channels = [value for pixel in pixels for value in pixel]
    
    # scramble the message with the key, then add its length in front.
    secret = xor_with_key(message.encode("utf-8") , key)
    payload = len(secret).to_bytes(4 ,"big") + secret
    bits = bytes_to_bits(payload)
    
    # make sure the image is big enough (1 bit per colour value).
    if len(bits) > len(channels):
        raise ValueError("the text is too big for fitting , the image cant hold this ")
    
    # LSB replacement - overwrite the last bit of each colour value.
    for i, b in enumerate(bits):
        # (value & ~1) clears the last bit, "| bit" sets it to our secret bit.
        channels[i] = (channels[i] & ~1) | bits
    
    # rebuild pixels (group back into R,G,B tuples) and save.
    new_pixels = [tuple(channels[i:i + 3]) for i in range(0, len(channels), 3)]
    stego = Image.new("RGB", img.size)
    stego.putdata(new_pixels)
    stego.save(output_path, format="PNG")  # PNG is lossless; JPEG would destroy the bits
    
    # save the decryption profile with pickle.
    profile = {
        "key_hash": hash_key(key),           # hash only, never the real key
        "message_length": len(secret),
        "source_image": image_path,
        "stego_image": output_path,
        "created": datetime.now().isoformat(timespec="seconds"),
    }
    save_profile(profile_path, profile)
    print(f"[+] Message hidden in '{output_path}'. Profile saved to '{profile_path}'.")