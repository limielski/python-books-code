rows = [("T1", "A"), ("T2", "B"), ("V1", "A")]
by_id = dict(rows)
for wanted in ("T1", "V1", "X"):
    steps = 0
    for key, station in rows:
        steps += 1
        if key == wanted:
            break
    print(wanted, steps, by_id.get(wanted))
