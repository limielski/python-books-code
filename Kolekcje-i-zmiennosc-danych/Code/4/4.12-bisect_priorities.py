from bisect import bisect_left, bisect_right, insort_right


priorities = [2, 3, 8, 8, 12]
first = bisect_left(priorities, 8)
end = bisect_right(priorities, 8)
print(first, end, priorities[first:end])

missing = bisect_left(priorities, 7)
print(missing, priorities[missing] == 7)
print("Koniec listy:", bisect_left(priorities, 20))

insort_right(priorities, 7)
print(priorities)
print("Pusta lista:", bisect_left([], 8))
