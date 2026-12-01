import hashlib
import re
from collections import defaultdict


def get_first_triplet(text):
    pattern = r"([a-zA-Z0-9])\1{2}"
    match = re.search(pattern, text)
    if match:
        return match.group()
    return None

def get_first_fivelets(text):
    pattern = r"([a-zA-Z0-9])\1{4}"
    all_match = re.findall(pattern, text)
    ret = [match[0] for match in all_match]
    return ret


p_input = 'cuanljph'
keys = 0
index = 0
hashes_with_triplets = []
hashes_with_fivelets = defaultdict(int)
for i in range(100000):
    md5_hash = p_input + str(i)
    repeat = 0
    while repeat < 2017:
        md5_hash = hashlib.md5(md5_hash.encode("utf-8")).hexdigest()
        repeat += 1
    triplet = get_first_triplet(md5_hash)
    fivelets = get_first_fivelets(md5_hash)
    if triplet:
        hashes_with_triplets.append((i,triplet[0]))
    if fivelets:
        hashes_with_fivelets[i] = fivelets


for ind, trplts in hashes_with_triplets:
    ch = trplts * 5
    for j in range(ind+1, ind + 1001):
        if j in hashes_with_fivelets:
            if trplts in hashes_with_fivelets[j]:
                keys += 1
                if keys == 64:
                    print(ind)
                    exit(0)
                break

