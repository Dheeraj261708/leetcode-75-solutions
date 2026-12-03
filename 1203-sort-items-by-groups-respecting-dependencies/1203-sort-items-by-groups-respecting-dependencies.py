from collections import defaultdict, deque


class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(set)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_grp = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                prev_grp = group[prev]
                if prev_grp != curr_grp and curr_grp not in group_graph[prev_grp]:
                    group_graph[prev_grp].add(curr_grp)
                    group_indegree[curr_grp] += 1

        def topo_sort(num_nodes, adj, indegree):
            queue = deque([u for u in range(num_nodes) if indegree[u] == 0])
            order = []
            while queue:
                u = queue.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == num_nodes else []
        group_order = topo_sort(total_groups, group_graph, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(n, item_graph, item_indegree)
        if not item_order:
            return []
        items_in_group = defaultdict(list)
        for item in item_order:
            items_in_group[group[item]].append(item)

        result = []
        for grp in group_order:
            result.extend(items_in_group[grp])

        return result