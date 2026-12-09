from t7r03_lab.pomiar import czujnik

print("Rodzic ze specyfikacji:", czujnik.__spec__.parent)
print("Moduł ładujący:", type(czujnik.__spec__.loader).__name__)
print("Starszy atrybut ustawiony:", "__loader__" in vars(czujnik))
