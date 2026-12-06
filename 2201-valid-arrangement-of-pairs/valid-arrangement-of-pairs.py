class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        out_deg = Counter()
        in_deg = Counter()

        for start, end in pairs:
            graph[start].append(end)
            out_deg[start] += 1
            in_deg[end] += 1

        start_node = pairs[0][0]
        for node in graph:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        result = []

        def dfs(u: int) -> None:
            while graph[u]:
                v = graph[u].pop()
                dfs(v)
                result.append([u, v])

        dfs(start_node)
        return result[::-1]
