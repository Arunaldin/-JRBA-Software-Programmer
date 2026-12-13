# Algorithm Complexity

| Function | Time complexity | Space complexity | Reason |
|---|---:|---:|---|
| `binary_search` | O(log n) | O(1) | The search interval is halved each iteration. |
| `merge_sort` | O(n log n) | O(n) | There are log n levels of merging and each level processes n items. |
| `find_duplicates` | O(n) average | O(n) | Each ID is checked in a set once; sets store seen and duplicate IDs. |
| `top_k_heaviest` | O(n log n) | O(n) | Sorting all n parcel entries dominates the work. |
| `shortest_route` | O((V + E) log V) | O(V + E) | Dijkstra uses a heap; graph and distance structures store vertices and edges. |
