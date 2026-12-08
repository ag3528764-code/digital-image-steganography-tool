### so what we are building actaully?

we are building a tool that hides the text inside the image and anyone who has no idea what is that sees the ordinary image but anywho with right key can see the hidden text inside the image as metadata

### the idea : steganography

> encryption makes the text unreadable but the ones knows that the secret exists , here by hidding the data inside the image seens ones unsuspected

> its like wirting the message with invisible ink on a paper

### logic of hiding

> a digital image is a grid of pixels , each pixels has three color values : (red, green, blue) : 0 to 255

> ex - (154, 201, 87)

> each number is stored in binary and last bit barely matters

> ex - 154 : 10011010 if we chage the last bit and make it 1 : 10011011 that is 155

> in the values between 0 - 255 , small 1 change is unnoticalble or barely noticable

> a 100 X 100 image has 10000 pixels : so total colour values : 30000 , this is all in bits (0 or 1) : 8 bits = 1 byte : so , 30000 bits has 3750 bytes ~ 3700 bytes of text

### working of the project

1. Hide mode : You give it an image, a message and a key. The tool checks the inputs, scrambles the message with the key, and writes the bits into the pixels. It saves a new PNG that looks identical to the original.

2. Reveal mode : You give it the new image and the key. The tool reads the last bits back, rebuilds the message, and unscrambles it with the key. A wrong key is rejected.

3. Profile file : Every time you hide a message, a small .pkl file is saved with settings such as the key's hash, the message length and the date. It works like a receipt, and the reveal step uses it to check your key.

### each module working

1. PIL is the "hands" of the project. It opens the image, gives us the pixel values, and saves the result.

2. re is the "security guard". It rejects bad keys (too short, odd symbols) and invalid messages before any work starts.

3. pickle is the "notebook". It saves and loads the profile as a Python object.

### reason to having this project

> this project touches the real security ideas : data hiding , input validation, key hashing and serialization

> it is eaasy to demo

> you can compare the two image side by side and sees who ones does carry the hidden text

### limits 

> output must be PNG ; JPEG compression would destroy the hidden bits

> XOR scrambling is basic hidding technique , but not a strong encryption

> someone with specialized tools can detect that data is hidden but without the secret key it doesnot read it 

### flowchart

ENCODING

1. User provides:  image + secret message + secret key + profile file name
        |
2. Validate (re):  key = 4-16 letters/digits, message = 1-1000 printable chars
        |
3. Open image (PIL), convert to RGB, flatten pixels into [R,G,B,R,G,B,...]
        |
4. Scramble: message bytes XOR key  ->  scrambled bytes
        |
5. Add header: [32-bit length] + [scrambled bytes]
        |
6. Convert everything to a list of bits (0s and 1s)
        |
7. Check capacity: bits needed <= 3 x width x height
        |
8. Replace ONLY the last bit of each colour value with one secret bit
   (v' = (v & ~1) | bit)
        |
9. Save as PNG (lossless)  ->  looks identical to the original
        |
10. Save profile with pickle: key hash, message length, image names, date

DECODING

1. User provides:  stego image + secret key + profile file
        |
2. Load profile (pickle), hash the entered key (SHA-256), compare with stored hash
   -> mismatch = stop with "Wrong key"
        |
3. Open image (PIL), flatten pixels into colour values
        |
4. Read last bits of the first 32 values  ->  message length
        |
5. Sanity check: the length must fit inside the image
        |
6. Read the next (length x 8) last bits  ->  scrambled bytes
        |
7. Unscramble: scrambled bytes XOR key  ->  original bytes
        |
8. Decode bytes to text  ->  show the hidden message