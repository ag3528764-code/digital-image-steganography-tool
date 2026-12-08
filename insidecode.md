### KEY_PATTERN = re.compile(r"^[A-Za-z0-9]{4,16}$")

> this defones the key pattern : how was the key actaully is 

> ^and $ is the anchor point that hook the stating and ending points and applied the rules same for until last

> [A-Za-z0-9] : first cpitail A to Z then samll a to z then 0 to 9 digit

> {4,16} : means the whole password is betwenn lenght min: 4 and max : 16

### MESSAGE_PATTERN = re.compile(r"^[\x20-\x7E]{1,1000}$") 

> ^ and $ tied ups the sating point and end point

> [\x20-\x7E] : this is hexa decimal for m of the the evry english charcter covering every range from small to cpitalt to all symbols

> \x20 : (ASCII 32) is the space character ( ).

> \x7E : (ASCII 126) is the tilde (~)

> {1,1000} : means minimum lenght of 1 to max lenght 1000

> Because this range strictly allows standard printable ASCII characters (32 through 126), it automatically rejects:
• Control characters (\x00–\x1F and \x7F), such as tabs (\t), carriage returns (\r), and null bytes.
• Emojis and non-English scripts (like Hindi, Arabic, or accented characters like é), since their Unicode values fall outside the basic ASCII table.
• Multi-line messages containing internal newline characters (\n), though a single trailing newline at the very end can still slip past $ in Python unless \Z is used.


### LENGHT_BITS = 32 (IMPORTANT)

> the first 32 bits of the hidden data are not the message, they are a number telling us how long the message is.

> when you decode the image , the tool reads the image pixels binary values , a image has 100000 of pixels , and only some of the pixels carry the message , tool must know where to stop reading 

> Without a length, it would keep reading and return garbage from the untouched pixels after your message


> ex - Say the scrambled message is 5 bytes long.

* Hiding: len(secret).to_bytes(4, "big") turns 5 into 4 bytes, which is 32 bits:
00000000 00000000 00000000 00000101

* These 32 bits go into the first 32 colour values, and the 40 bits of the message (5 × 8) follow right after.

* Revealing: the decoder reads the first LENGTH_BITS (32) last-bits, converts them back to the number 5, and then knows to read exactly 5 × 8 = 40 more bits and stop.

