import sys

from t7r03_service.model import make_group
from t7r03_service.raporty import present

if __name__ == "__main__":
    present(make_group(), "--station" in sys.argv[1:], "--group" in sys.argv[1:])
