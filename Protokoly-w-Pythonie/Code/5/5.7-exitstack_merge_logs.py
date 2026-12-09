from contextlib import ExitStack


def merge_logs(filenames, output_path):
    with ExitStack() as stack:
        out_file = stack.enter_context(open(output_path, "w", encoding="utf-8"))
        # Otwieramy dowolną liczbę plików wejściowych w pętli:
        in_files = [
            stack.enter_context(open(name, "r", encoding="utf-8"))
            for name in filenames
        ]
        for f in in_files:
            out_file.write(f.read())
    # W tym miejscu wszystkie pliki (wejściowe i wyjściowy) są już bezpiecznie zamknięte!
