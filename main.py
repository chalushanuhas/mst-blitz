import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Pack each edge into one int: weight in the high bits (w < 2^62),
    # then u and v (each < 50000 < 2^16). Sorting packed ints orders by
    # weight and is faster than sorting tuples.
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        if u == v:
            continue
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    try:
        name = os.listdir('/input')[0]
    except (FileNotFoundError, IndexError):
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + '\n')
        return
    with open('/input/' + name, 'rb') as f:
        ans = solve(f.read())
    out = '/output/' + (name[:-3] if name.endswith('.in') else name) + '.out'
    with open(out, 'w') as f:
        f.write(str(ans) + '\n')


if __name__ == '__main__':
    main()
