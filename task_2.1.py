import matplotlib.pyplot as plt
from matplotlib_venn import venn3

rock = {101,102,103,105,107,109,110,112,115,118}
pop  = {102,104,105,106,108,110,111,113,115,117}
jazz = {103,105,108,110,112,114,115,116,119,120}

# Загальне охоплення
all_users = rock | pop | jazz

# Всі три жанри
all_three = rock & pop & jazz

# Чисті рокери
pure_rock = rock - pop - jazz

# Рівно два жанри
two_genres = (rock & pop | rock & jazz | pop & jazz) - all_three

print("Загальне охоплення:", len(all_users))
print("Меломани:", all_three)
print("Чисті рокери:", pure_rock)
print("Рівно два жанри:", two_genres)

# Діаграма Венна
venn3([rock, pop, jazz], set_labels=("Rock", "Pop", "Jazz"))
plt.title("Перетин аудиторій музичних жанрів")
plt.show()
