from collections import deque

queue = deque(["Asha", "Ravi", "Meena"])

while queue:
    print("Serving", queue.popleft())