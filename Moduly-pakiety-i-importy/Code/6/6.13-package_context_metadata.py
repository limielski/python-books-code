import t7r06_lab.context as context

print("Rodzic ze specyfikacji:", context.__spec__.parent)
print("Starszy atrybut ustawiony:", "__package__" in vars(context))
