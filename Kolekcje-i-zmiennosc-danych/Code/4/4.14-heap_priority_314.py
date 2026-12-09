from heapq import heappop_max, heappush_max


queue = []
jobs = [("A", 8), ("B", 8), ("C", 3)]
for order, (job, priority) in enumerate(jobs):
    heappush_max(queue, (priority, -order, job))

while queue:
    priority, negative_order, job = heappop_max(queue)
    print(job, priority)
