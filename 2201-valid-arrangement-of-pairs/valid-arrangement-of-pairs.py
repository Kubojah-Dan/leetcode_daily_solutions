class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj: dict[int, list[int]] = defaultdict(list)
        balance: dict[int, int] = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            balance[u] += 1
            balance[v] -= 1

        start_node = pairs[0][0]
        for node, diff in balance.items():
            if diff == 1:
                start_node = node
                break
        route: list[int] = []
        stack: list[int] = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                nxt = adj[curr].pop()
                stack.append(nxt)
            else:
                route.append(stack.pop())

        route.reverse()
        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]