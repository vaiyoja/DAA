import heapq

def huffman(chars, freq):
    heap = [[freq[i], chars[i]] for i in range(len(chars))]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        heapq.heappush(heap, [
            left[0] + right[0],
            [left[1], right[1]]
        ])

    def print_codes(node, code=""):
        if isinstance(node, str):
            print(node, ":", code or "0")
        else:
            print_codes(node[0], code + "0")
            print_codes(node[1], code + "1")

    print_codes(heap[0][1])


chars = ['A', 'B', 'C', 'D']
freq = [5, 1, 6, 3]

print("Huffman Codes:")
huffman(chars, freq)