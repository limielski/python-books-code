print("Załadowano raport zespołu")

def report(group):
    return "Zespół: " + " | ".join(group.reports())
