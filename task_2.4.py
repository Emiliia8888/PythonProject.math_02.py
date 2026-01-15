import matplotlib.pyplot as plt
import networkx as nx

# ----------------------------
# 1. Список співробітників
employees = ["Анна", "Богдан", "Віктор", "Ганна", "Дмитро", "Євген"]

# 2. Список суміжності (словник)
adj_list = {
    "Анна": ["Богдан", "Віктор", "Ганна"],
    "Богдан": ["Анна", "Віктор", "Дмитро"],
    "Віктор": ["Анна", "Богдан", "Ганна", "Дмитро"],
    "Ганна": ["Анна", "Віктор", "Євген"],
    "Дмитро": ["Богдан", "Віктор", "Євген"],
    "Євген": ["Ганна", "Дмитро"]
}

print("Список суміжності:")
for k, v in adj_list.items():
    print(f"{k}: {v}")
print("-"*50)

# 3. Матриця суміжності
n = len(employees)
adj_matrix = [[0]*n for _ in range(n)]
index = {name: i for i, name in enumerate(employees)}

for person, neighbors in adj_list.items():
    for neighbor in neighbors:
        i = index[person]
        j = index[neighbor]
        adj_matrix[i][j] = 1

print("Матриця суміжності:")
print("   " + "  ".join(employees))
for i, row in enumerate(adj_matrix):
    print(f"{employees[i]} {row}")
print("-"*50)

# 4. Список ребер (унікальні)
edges = set()
for person, neighbors in adj_list.items():
    for neighbor in neighbors:
        edge = tuple(sorted([person, neighbor]))
        edges.add(edge)
edges = list(edges)

print("Список ребер (унікальні):")
for e in edges:
    print(e)
print("-"*50)

# 5. Степені вершин
degrees = {person: len(neighbors) for person, neighbors in adj_list.items()}
print("Степені вершин (кількість зв'язків):")
for person, deg in degrees.items():
    print(f"{person}: {deg}")

max_deg = max(degrees.values())
min_deg = min(degrees.values())
most_social = [p for p, d in degrees.items() if d == max_deg]
least_social = [p for p, d in degrees.items() if d == min_deg]

print(f"Найбільш комунікабельні: {most_social} ({max_deg} зв'язки)")
print(f"Найменш комунікабельні: {least_social} ({min_deg} зв'язки)")
print("-"*50)

# 6. Теорема про суму степенів
sum_degrees = sum(degrees.values())
num_edges = len(edges)
print(f"Сума степенів усіх вершин: {sum_degrees}")
print(f"Кількість унікальних ребер: {num_edges}")
print(f"Подвоєна кількість ребер: {2*num_edges}")
print(f"Перевірка теореми: {sum_degrees == 2*num_edges}")
print("-"*50)

# ----------------------------
# 7. Малювання графа
G = nx.Graph()
G.add_nodes_from(employees)
G.add_edges_from(edges)

# Кольори вузлів: найбільш комунікабельний — помаранчевий, найменш — сірий, інші — сині
node_colors = []
for emp in employees:
    if emp in most_social:
        node_colors.append('orange')
    elif emp in least_social:
        node_colors.append('lightgray')
    else:
        node_colors.append('skyblue')

# Розташування вузлів
pos = nx.spring_layout(G, seed=42)

# Малюємо вузли
nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=1500)

# Малюємо ребра
nx.draw_networkx_edges(G, pos, width=2)

# Підписи вузлів
nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')

plt.title("Соціальна мережа компанії", fontsize=14)
plt.axis('off')
plt.show()
