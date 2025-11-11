import heapq
'''
class Node:
    def __init__(self,char,freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self,other):
        return self.freq<other.freq
    

    
def freq_cal(s:str):
    freq_map = {}
    for char in s:
        freq_map[char] = freq_map.get(char,0)+1
    return freq_map

def build_huff_tree(freq_map):
    heap = []
    for char,freq in freq_map.items():
        node = Node(char,freq)
        heapq.heappush(heap,node)
    
    if len(heap) == 1:
        node = heapq.heappop(heap)
        root = Node(None,node.freq)
        root.left = node
        return root

    while(len(heap)>1):
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(None,left.freq+right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap,merged)

    return heap[0]

def generate_codes(root):
    if root is None:
        return {}
    
    codes = {}
    
    def traverse(node,curr_code):
        if node is None:
            return 
        
        if node.char is not None:
            codes[node.char] = curr_code if curr_code else "0"
            return 
        
        traverse(node.left,curr_code+"0")
        traverse(node.right,curr_code+"1")

    traverse(root,"")
    return codes

def encode(text,codes):
    encoded = ""
    for char in text:
        encoded += codes[char]
    return encoded



def huffman_coding(text):
    # Step 1: Calculate frequencies
    freq_map = freq_cal(text)
    print(f"Frequencies: {freq_map}")
    
    # Step 2: Build tree
    root = build_huff_tree(freq_map)
    
    # Step 3: Generate codes
    codes = generate_codes(root)
    print(f"Huffman Codes: {codes}")
    
    # Step 4: Encode
    encoded = encode(text, codes)
    print(f"Encoded: {encoded}")
    print(f"Original size: {len(text) * 8} bits")
    print(f"Compressed size: {len(encoded)} bits")
    print(f"Compression: {100 * (1 - len(encoded)/(len(text)*8)):.1f}% saved")
    
    # Step 5: Decode
    
    
# Test it!
text = "AAAAABBBCCDE"
huffman_coding(text)

'''

import heapq

#class to define node stucture and comporator
class Node:

    def __init__(self,char,freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self,other):
        return self.freq< other.freq
    

def cal_freq(text):
    freq_map = {}
    for c in text:
        freq_map[c] = freq_map.get(c,0)+1
    return freq_map

def build_tree(freq_map):
    heap = []
    for char,freq in freq_map.items():
        node = Node(char,freq)
        heapq.heappush(heap,node)

    if(len(heap)==1):
        node = heapq.heappop(heap)
        root = Node(None,node.freq)
        root.left = node
        return root

    while(len(heap)>1):
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(None,left.freq+right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap,merged)

    return heap[0]

def gen_code(root):
    if root is None:
        return None
    
    codes = {}
    def traverse(node,curr_code):

        if(node is None):
            return 
        if(node.char is not None):
            codes[node.char] = curr_code if curr_code else "0"
            return 

        traverse(node.left,curr_code+'0')
        traverse(node.right,curr_code+'1')
    
    traverse(root,"")
    return codes

def encode(text,codes):
    op = ""
    for c in text:
        op += codes[c]
    return op

text = "AAAAABBBCCDE" 
freq = cal_freq(text)
root = build_tree(freq)
codes = gen_code(root)
op = encode(text,codes)
print(op)
