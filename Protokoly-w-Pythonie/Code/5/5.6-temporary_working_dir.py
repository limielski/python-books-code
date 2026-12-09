from contextlib import contextmanager
import os


@contextmanager
def temporary_working_dir(target_dir):
    previous_dir = os.getcwd()
    os.chdir(target_dir)
    try:
        yield target_dir
    finally:
        # Gwarantuje powrót do poprzedniego folderu nawet po błędzie!
        os.chdir(previous_dir)
