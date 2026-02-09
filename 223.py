def top_k_frequent(lst, k):
    freq = {}

    for num in lst:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    sorted_elements = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    top_k = [item[0] for item in sorted_elements[:k]]
    return top_k

lst = [10, 12, 45, 10, 12, 50, 10]
k = int(input("Enter value of k: "))
top_k = top_k_frequent(lst, k)
print(f"Top {k} most frequent elements are: {', '.join(map(str, top_k))}")
