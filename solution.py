import sys
from collections import defaultdict


class DSU:
    __slots__ = ("parent", "rank")

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
     
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> None:
        x = self.find(x)
        y = self.find(y)
        if x == y:
            return
        if self.rank[x] < self.rank[y]:
            x, y = y, x
        self.parent[y] = x
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1


def normalize(token: str) -> str:
  
    return "".join(
        ch.lower()
        for ch in token
        if ch.isalpha() or ch == "'"
    )


def main():
    data = sys.stdin

    first_line = next(data, None)
    if first_line is None:
        return
    first_line = first_line.strip()
    if not first_line:
        return

    K = int(first_line)

    word_to_id = {}   
    id_to_word = []    
    word_lengths = []   
    tokens_ids = []      

    for line in data:
        if line.strip() == "":
            break
        for raw in line.strip().split():
            norm = normalize(raw)
            if not norm:
                continue
            if norm not in word_to_id:
                idx = len(id_to_word)
                word_to_id[norm] = idx
                id_to_word.append(norm)
                word_lengths.append(len(norm))
            tokens_ids.append(word_to_id[norm])

    M = len(id_to_word)
    if M == 0:
        return

    dsu = DSU(M)


    pattern_rep = {}  
    for idx, word in enumerate(id_to_word):
        if word_lengths[idx] < 2:
            continue  
        L = word_lengths[idx]
        for i in range(L):
            pattern = word[:i] + '*' + word[i + 1:]
            rep = pattern_rep.get(pattern)
            if rep is not None:
                dsu.union(idx, rep)
            else:
                pattern_rep[pattern] = idx


    for idx, word in enumerate(id_to_word):
        if word_lengths[idx] < 2:
            continue 
        for c in ('e', 's'):
            w_ext = word + c
            jdx = word_to_id.get(w_ext)
            if jdx is not None:
                dsu.union(idx, jdx)

    T = len(tokens_ids)
    if T == 0:
        return


    token_roots = [0] * T
    for i, wid in enumerate(tokens_ids):
        token_roots[i] = dsu.find(wid)



    group_freq = defaultdict(int) 

    for i, root in enumerate(token_roots):
        left = max(0, i - K)
        right = min(T - 1, i + K)
        found = False
        for j in range(left, right + 1):
            if j == i:
                continue
            if token_roots[j] == root:
                group_freq[root] += 1
                found = True
                break


    if not group_freq:

        return


    group_rep = {} 
    for idx, word in enumerate(id_to_word):
        root = dsu.find(idx)
        if root not in group_freq:
            continue 
        cur = group_rep.get(root)
        if cur is None or word < cur:
            group_rep[root] = word



    groups = []
    for root, freq in group_freq.items():
        rep = group_rep[root]
        groups.append((rep, freq))


    groups.sort(key=lambda x: (-x[1], x[0]))

    out_lines = [f"{rep}: {freq}" for rep, freq in groups]
    sys.stdout.write("\n".join(out_lines))


if __name__ == "__main__":
    main()