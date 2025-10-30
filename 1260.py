from collections import deque

n, m, v = map(int, input().split())

graph = {i: [] for i in range(1, n + 1)}
visited1 = set()
visited2 = set()
stack = [v]
queue = deque([v])
dfs_result = []
bfs_result = []

# 그래프 생성
for _ in range(m):
    num1, num2 = map(int, input().split())
    graph[num1].append(num2)
    graph[num2].append(num1)

for i in graph:
    graph[i].sort()

# DFS
while stack:
    node = stack.pop()
    if node not in visited1:
        dfs_result.append(node)
        visited1.add(node)
        stack.extend(reversed(graph[node])) # 뒤부터 빼는 거 방지

# BFS
while queue:
    node = queue.popleft()
    if node not in visited2:
        bfs_result.append(node)
        visited2.add(node)
        queue.extend(graph[node])

print(*dfs_result)
print(*bfs_result)