import hashlib
import re
from collections import defaultdict


def get_first_triplet(text):
    pattern = r"([a-zA-Z0-9])\1{2}"
    match = re.search(pattern, text)
    if match:
        return match.group()
    return None

def get_fivelets(text):
    pattern = r"([a-zA-Z0-9])\1{4}"
    match = re.search(pattern, text)
    if match:
        return match.group()
    return None


p_input = 'cuanljph'
keys = 0
index = 0
hashes_with_triplets = []
hashes_with_fivelets = defaultdict(int)
for i in range(100000):
    md5_hash = p_input + str(i)

    triplet = get_first_triplet(md5_hash)
    fivelet = get_fivelets(md5_hash)
    if triplet:
        hashes_with_triplets.append((i,triplet[0]))
    if fivelet:
        hashes_with_fivelets[i] = fivelet[0]


for ind, trplts in hashes_with_triplets:
    for j in range(ind+1, ind + 1001):
        if j in hashes_with_fivelets:
            if trplts == hashes_with_fivelets[j]:
                keys += 1
        if keys == 64:
            print(ind)
            exit(0)
