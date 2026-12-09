def run_with_log(action):
    print("START")
    result = action()
    print("KONIEC")
    return result
