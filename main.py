"""Exact minimum vertex cover size for a batch of undirected graphs.

Minimum vertex cover = N - (maximum independent set size), so each graph is
solved as a maximum independent set problem over vertex bitmasks:

- connected components are solved apart and summed;
- degree-0 and degree-1 vertices are taken into the independent set at once
  (a leaf always belongs to some maximum independent set), repeatedly;
- the remaining core is finished with a Tomita-style maximum-clique branch
  and bound on the complement graph, pruned by a greedy colouring bound and
  seeded with a greedy independent set.

Reads the batch from the single .in file in the input directory
(MAKEFUN_INPUT_DIR, else /input) and writes one answer per line to the
matching .out file in the output directory (MAKEFUN_OUTPUT_DIR, else
/output).
"""

import os


def _colour_sort(cands, comp_adj):
    """Greedy colouring of the clique graph; colours come out nondecreasing."""
    order = []
    colours = []
    uncoloured = cands
    colour = 0
    while uncoloured:
        colour += 1
        rest = []
        class_mask = 0
        for v in uncoloured:
            if comp_adj[v] & class_mask == 0:
                order.append(v)
                colours.append(colour)
                class_mask |= 1 << v
            else:
                rest.append(v)
        uncoloured = rest
    return order, colours


def _max_clique(verts, comp_adj, best):
    """Tomita branch and bound; returns the clique size, at least `best`."""
    order, colours = _colour_sort(verts, comp_adj)

    def expand(size, order, colours):
        nonlocal best
        for i in range(len(order) - 1, -1, -1):
            if size + colours[i] <= best:
                return
            v = order[i]
            nbrs = comp_adj[v]
            new_cands = [u for u in order[:i] if (nbrs >> u) & 1]
            if new_cands:
                sub_order, sub_colours = _colour_sort(new_cands, comp_adj)
                expand(size + 1, sub_order, sub_colours)
            elif size + 1 > best:
                best = size + 1

    expand(0, order, colours)
    return best


def _greedy_independent(adj, alive):
    """Greedy independent set, always taking a lowest-degree vertex left."""
    count = 0
    rest = alive
    while rest:
        pick = -1
        pick_deg = 100
        m = rest
        while m:
            bit = m & -m
            v = bit.bit_length() - 1
            deg = (adj[v] & rest).bit_count()
            if deg < pick_deg:
                pick_deg = deg
                pick = v
                if deg == 0:
                    break
            m ^= bit
        count += 1
        rest &= ~(adj[pick] | (1 << pick))
    return count


def _independent_size(adj, alive):
    """Exact maximum independent set size of the induced subgraph on `alive`."""
    if not alive:
        return 0
    # Split off one connected component if the graph is disconnected.
    seed = alive & -alive
    comp = seed
    frontier = seed
    while frontier:
        reach = 0
        m = frontier
        while m:
            bit = m & -m
            reach |= adj[bit.bit_length() - 1]
            m ^= bit
        frontier = reach & alive & ~comp
        comp |= frontier
    if comp != alive:
        return _independent_size(adj, comp) + _independent_size(adj, alive ^ comp)
    # Degree-0 / degree-1 reductions.
    m = alive
    while m:
        bit = m & -m
        v = bit.bit_length() - 1
        nbrs = adj[v] & alive
        if nbrs == 0:
            return 1 + _independent_size(adj, alive ^ bit)
        if nbrs & (nbrs - 1) == 0:
            return 1 + _independent_size(adj, alive & ~(bit | nbrs))
        m ^= bit
    # Core: maximum clique on the complement graph.
    verts = []
    m = alive
    while m:
        bit = m & -m
        verts.append(bit.bit_length() - 1)
        m ^= bit
    comp_adj = [0] * len(adj)
    for v in verts:
        comp_adj[v] = alive & ~adj[v] & ~(1 << v)
    # Highest complement degree first tightens the initial colouring bound.
    verts.sort(key=lambda v: -comp_adj[v].bit_count())
    seed_best = _greedy_independent(adj, alive)
    return _max_clique(verts, comp_adj, seed_best)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        answers.append(str(n - _independent_size(adj, (1 << n) - 1)))
    return ("\n".join(answers) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = []
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
                fh.write(result)
    else:
        import sys

        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
