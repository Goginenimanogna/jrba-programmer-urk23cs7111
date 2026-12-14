
# AI-assisted (ChatGPT), checked by me.

def binary_search(sorted_items, target):
    """Find the target in a sorted list and return its index, or -1."""

    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2

        if sorted_items[mid] == target:
            return mid

        elif sorted_items[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1

# AI-assisted (ChatGPT), checked by me.

def merge_sort(items, key=None):
    """Return a new stable list sorted in ascending order."""

    if key is None:
        key = lambda item: item

    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2

    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

# AI-assisted (ChatGPT), checked by me.

def find_duplicates(ids):
    """Return repeated IDs only once, sorted alphabetically."""

    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    return sorted(duplicates)

# AI-assisted (ChatGPT), checked by me.

def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""

    if k <= 0:
        return []

    # Sort by weight (highest first), then parcel ID (A-Z).
    ordered = merge_sort(
        parcels,
        key=lambda parcel: (-parcel["weight"], parcel["id"])
    )

    result = []

    for parcel in ordered:
        if len(result) == k:
            break

        result.append(parcel["id"])

    return result

# AI-assisted (ChatGPT), checked by me.

def build_graph(rows):
    """Build a bidirectional road graph from road records."""

    graph = {}

    for row in rows:
        town1 = row["from_town"]
        town2 = row["to_town"]
        distance = row["km"]

        if town1 not in graph:
            graph[town1] = {}

        if town2 not in graph:
            graph[town2] = {}

        graph[town1][town2] = distance
        graph[town2][town1] = distance

    return graph

# AI-assisted (ChatGPT), checked by me.

import heapq


def shortest_route(graph, start, end):
    """Find the shortest route between two towns using Dijkstra's algorithm."""

    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return (0, [start])

    distances = {start: 0}
    previous = {}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_town = heapq.heappop(priority_queue)

        if current_distance > distances[current_town]:
            continue

        if current_town == end:
            break

        for neighbor, distance in graph[current_town].items():
            new_distance = current_distance + distance

            if neighbor not in distances or new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_town
                heapq.heappush(priority_queue, (new_distance, neighbor))

    if end not in distances:
        return (None, [])

    route = []
    current_town = end

    while current_town != start:
        route.append(current_town)
        current_town = previous[current_town]

    route.append(start)
    route.reverse()

    return (distances[end], route)
