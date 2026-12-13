# AI-assisted (ChatGPT), checked by me
import heapq


def binary_search(sorted_items, target):
    """Return the index of target in a sorted list, or -1 when absent."""
    low, high = 0, len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# AI-assisted (ChatGPT), checked by me
def merge_sort(items, key=None):
    """Return a stable sorted copy of items without changing the input."""
    get_key = (lambda item: item) if key is None else key

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if get_key(left[i]) <= get_key(right[j]):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def sort(values):
        if len(values) <= 1:
            return values[:]
        middle = len(values) // 2
        return merge(sort(values[:middle]), sort(values[middle:]))

    return sort(list(items))


def find_duplicates(ids):
    """Return duplicate IDs once each, sorted alphabetically."""
    seen, duplicates = set(), set()
    for item in ids:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return sorted(duplicates)


def top_k_heaviest(parcels, k):
    """Return up to k parcel IDs ordered by descending weight then ID."""
    if k <= 0:
        return []
    ordered = sorted(parcels, key=lambda parcel: (-parcel[1], parcel[0]))
    return [parcel_id for parcel_id, _ in ordered[:k]]


def build_graph(rows):
    """Build an undirected weighted adjacency dictionary from road rows."""
    graph = {}
    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km
    return graph


def shortest_route(graph, start, end):
    """Return the shortest distance and town path using Dijkstra's algorithm."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")
    if end not in graph:
        raise ValueError(f"Unknown town: {end}")
    if start == end:
        return 0, [start]

    distances = {start: 0}
    previous = {}
    queue = [(0, start)]

    while queue:
        distance, town = heapq.heappop(queue)
        if distance != distances.get(town):
            continue
        if town == end:
            path = [end]
            while path[-1] != start:
                path.append(previous[path[-1]])
            path.reverse()
            return distance, path
        for neighbour, road_km in graph[town].items():
            candidate = distance + road_km
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                previous[neighbour] = town
                heapq.heappush(queue, (candidate, neighbour))
    return None, []
