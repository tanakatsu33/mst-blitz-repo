import os
import sys


def mst(n, m, values):
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = list(zip(values[4::3], values[2::3], values[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    remaining = n - 1
    for weight, u, v in edges:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u == v:
            continue
        if size[u] < size[v]:
            u, v = v, u
        parent[v] = u
        size[u] += size[v]
        total += weight
        remaining -= 1
        if not remaining:
            return total
    return -1


def main():
    input_dir = sys.argv[1] if len(sys.argv) > 1 else '/input'
    output_dir = sys.argv[2] if len(sys.argv) > 2 else '/output'
    filename = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, filename), 'rb') as source:
        values = list(map(int, source.read().split()))
    n, m = values[:2]
    answer = mst(n, m, values)
    with open(os.path.join(output_dir, filename[:-3] + '.out'), 'w') as target:
        target.write(str(answer) + '\n')


if __name__ == '__main__':
    main()
