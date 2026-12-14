
# Algorithm Time and Space Complexity

## 1. binary_search()
- Time Complexity: O(log n)
- Space Complexity: O(1)
- Reason: The search area is divided into half during every iteration.

## 2. merge_sort()
- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Reason: The list is divided into smaller parts and merged in sorted order.

## 3. find_duplicates()
- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Reason: Sets identify duplicates efficiently, and sorting the duplicate IDs takes O(n log n).

## 4. top_k_heaviest()
- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Reason: Merge sort arranges parcels by weight and ID before selecting the first k items.

## 5. shortest_route()
- Time Complexity: O((V + E) log V)
- Space Complexity: O(V + E)
- Reason: Dijkstra's algorithm uses a priority queue to find the shortest route.
