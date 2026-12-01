curr_state = '10111100110001111'
final_len = 35651584

while len(curr_state) < final_len:
    a = curr_state
    b = curr_state
    b = b[::-1]
    b = b.replace('0','2')
    b = b.replace('1','0')
    b = b.replace('2','1')
    curr_state = a + '0' + b

curr_state = curr_state[:final_len]

checksum = bytes(int(char) for char in curr_state)
while len(checksum) % 2 == 0:
    a_bytes = checksum[::2]
    b_bytes = checksum[1::2]
    checksum = bytes((x ^ y) ^ 1 for x, y in zip(a_bytes, b_bytes))

print(''.join(str(res) for res in checksum))