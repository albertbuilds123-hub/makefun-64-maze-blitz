# 64-maze blitz: BFS on a wall-padded grid, flat indices.
import os

HASH = 35  # ord('#')
S_CH = 83  # ord('S')
E_CH = 69  # ord('E')


def solve_one(grid, r, c, s, e):
    # BFS over flat indices on a wall-padded grid, so no bounds checks:
    # every neighbour is either open or '#'.
    w = c + 2
    dist = [-1] * ((r + 2) * w)
    dist[s] = 0
    q = [s]
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        d = dist[u] + 1
        if u == e:
            return dist[u]
        v = u - w
        if dist[v] < 0 and grid[v] != HASH:
            dist[v] = d
            q.append(v)
        v = u + w
        if dist[v] < 0 and grid[v] != HASH:
            dist[v] = d
            q.append(v)
        v = u - 1
        if dist[v] < 0 and grid[v] != HASH:
            dist[v] = d
            q.append(v)
        v = u + 1
        if dist[v] < 0 and grid[v] != HASH:
            dist[v] = d
            q.append(v)
    return -1


def main():
    inp = os.listdir('/input')
    with open(os.path.join('/input', inp[0]), 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        r, c = map(int, lines[pos].split())
        pos += 1
        w = c + 2
        pad = b'#' * w
        rows = [pad]
        s = e = -1
        for i in range(r):
            row = lines[pos]
            pos += 1
            si = row.find(b'S')
            if si >= 0:
                s = (i + 1) * w + si + 1
            ei = row.find(b'E')
            if ei >= 0:
                e = (i + 1) * w + ei + 1
            rows.append(b'#' + row + b'#')
        rows.append(pad)
        grid = b''.join(rows)
        out.append(str(solve_one(grid, r, c, s, e)))
    os.makedirs('/output', exist_ok=True)
    out_id = os.path.splitext(inp[0])[0]
    with open(os.path.join('/output', out_id + '.out'), 'w') as f:
        f.write('\n'.join(out))
        f.write('\n')


if __name__ == '__main__':
    main()
