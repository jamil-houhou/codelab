from collections import deque

# Stack: last in, first out (LIFO)
history = []
for page in ["home", "news", "sport"]:
    history.append(page)
print("Back to:", history.pop())
print("Stack now:", history)

# Queue: first in, first out (FIFO)
queue = deque()
for client in ["Ali", "Sara", "Omar"]:
    queue.append(client)
print("Serving:", queue.popleft())
print("Waiting:", list(queue))

# Use a stack to check brackets
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(balanced("(a[b]{c})"), balanced("(a]"))
