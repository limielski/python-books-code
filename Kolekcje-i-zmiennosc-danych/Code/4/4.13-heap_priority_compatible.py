from heapq import heappop, heappush


queue = []
jobs = [("A", 8), ("B", 8), ("C", 3)]
for order, (job, priority) in enumerate(jobs):
    heappush(queue, (-priority, order, job))

while queue:
    negative_priority, order, job = heappop(queue)
    print(job, -negative_priority)
