class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph: dict[int, list[int]] = defaultdict(list)
        item_indegree = [0] * n

        group_graph: dict[int, set[int]] = defaultdict(set)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_graph[prev_group]:
                    group_graph[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(
            num_nodes: int,
            adj: dict[int, list[int]] | dict[int, set[int]],
            indegree: list[int],
        ) -> list[int]:
            queue = deque([node for node in range(num_nodes) if indegree[node] == 0])
            order: list[int] = []

            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)

            return order if len(order) == num_nodes else []

        group_order = topo_sort(total_groups, group_graph, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(n, item_graph, item_indegree)
        if not item_order:
            return []

        items_in_group: dict[int, list[int]] = defaultdict(list)
        for item in item_order:
            items_in_group[group[item]].append(item)

        result: list[int] = []
        for g in group_order:
            result.extend(items_in_group[g])

        return result
    