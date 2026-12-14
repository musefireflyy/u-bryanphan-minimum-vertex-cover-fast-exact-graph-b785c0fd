# Minimum Vertex Cover: Fast Exact Graph Kernel

Entry for the make.fun bounty "Minimum Vertex Cover: Fast Exact Graph Kernel": exact minimum vertex cover size across up to 64 undirected graphs in pure Python, least CPU wins.

[![make.fun bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/musefireflyy/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/musefireflyy/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

`main.py` reads the batch from the single `.in` file in `/input` (honoring `MAKEFUN_INPUT_DIR` when set) and writes one exact minimum vertex cover size per line to the matching `.out` file in `/output` (honoring `MAKEFUN_OUTPUT_DIR` when set). It solves each graph as a maximum independent set over vertex bitmasks (cover = N - independent set): connected components apart, degree-0/1 reductions, then a Tomita maximum-clique branch and bound on the complement graph with a greedy colouring bound.
