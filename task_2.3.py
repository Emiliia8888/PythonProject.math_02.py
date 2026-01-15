import math

# Кількість кандидатів у кожній групі
backend_candidates = 8
frontend_candidates = 6
designer_candidates = 4

# Необхідна кількість у команді
backend_needed = 2
frontend_needed = 2
designer_needed = 1

# Обчислення кількості способів вибору
backend_ways = math.comb(backend_candidates, backend_needed)
frontend_ways = math.comb(frontend_candidates, frontend_needed)
designer_ways = math.comb(designer_candidates, designer_needed)

# Загальна кількість можливих команд (правило множення)
total_teams = backend_ways * frontend_ways * designer_ways

# Вивід результатів
print(f"Кількість способів обрати {backend_needed} Back-end розробників з {backend_candidates}: {backend_ways}")
print(f"Кількість способів обрати {frontend_needed} Front-end розробників з {frontend_candidates}: {frontend_ways}")
print(f"Кількість способів обрати {designer_needed} дизайнера з {designer_candidates}: {designer_ways}")
print("-" * 60)
print(f"Загальна кількість можливих унікальних складів команди: {total_teams}")
