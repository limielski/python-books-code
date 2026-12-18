from t7r04_lab.pomiar.relative import reading
from t7r04_lab.pomiar.north import adjust
from t7r04_lab.pomiar import relative

print("Reading:", *reading(40))
print("Same:", relative.adjust is adjust)
