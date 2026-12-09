def perform(name, workshop):
    if name == "note":
        workshop.notes.append("Gotowe")
    elif name == "measure":
        workshop.measurements += 1
    else:
        raise ValueError("unknown operation")
