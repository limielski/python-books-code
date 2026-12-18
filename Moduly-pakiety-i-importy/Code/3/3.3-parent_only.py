import sys
import t7r03_lab

print("Package:", hasattr(t7r03_lab, "__path__"))
print("Label:", t7r03_lab.label)
print("Child loaded:", "t7r03_lab.pomiar" in sys.modules)
