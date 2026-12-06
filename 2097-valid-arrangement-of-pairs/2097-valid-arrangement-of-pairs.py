from collections import defaultdict


class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        graph = defaultdict(list)
        out_degree = defaultdict(int)
        in_degree = defaultdict(int)
        for start, end in pairs:
            graph[start].append(end)
            out_degree[start] += 1
            in_degree[end] += 1
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
        route = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if graph[curr]:
                next_node = graph[curr].pop()
                stack.append(next_node)
            else:
                route.append(stack.pop())

        route.reverse()
        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]