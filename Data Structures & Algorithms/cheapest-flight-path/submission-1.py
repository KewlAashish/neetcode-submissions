from collections import defaultdict, deque

class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):

        graph = defaultdict(list)

        for u, v, cost in flights:
            graph[u].append((v, cost))

        dist = [float("inf")] * n
        dist[src] = 0

        queue = deque([(src, 0)])

        for _ in range(k + 1):

            for _ in range(len(queue)):

                airport, cost = queue.popleft()

                for child, child_cost in graph[airport]:

                    new_cost = cost + child_cost

                    if new_cost < dist[child]:

                        dist[child] = new_cost

                        queue.append((child, new_cost))

        return -1 if dist[dst] == float("inf") else dist[dst]