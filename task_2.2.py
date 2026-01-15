def check_access(is_employee, is_verified, is_premium, is_admin, is_banned):
    base = is_employee and is_verified and not is_banned

    premium = (is_employee or is_premium) and is_verified and not is_banned

    admin = is_admin and is_verified and not is_banned

    secret = (is_admin or (is_employee and is_premium)) and is_verified and not is_banned

    return {
        'Base': base,
        'Premium': premium,
        'Admin': admin,
        'Secret': secret
    }
from itertools import product


print("Emp Ver Prem Adm Ban | Base Prem Adm Secr")
print("-" * 55)

full_access_count = 0
premium_without_base = []

for is_employee, is_verified, is_premium, is_admin, is_banned in product([True, False], repeat=5):
    access = check_access(is_employee, is_verified, is_premium, is_admin, is_banned)

    values = [
        is_employee, is_verified, is_premium, is_admin, is_banned,
        access['Base'], access['Premium'], access['Admin'], access['Secret']
    ]

    print("  ".join(str(int(v)) for v in values[:5]), end=" | ")
    print("  ".join(str(int(v)) for v in values[5:]))

    # Аналіз
    if all(access.values()):
        full_access_count += 1

    if access['Premium'] and not access['Base']:
        premium_without_base.append(
            (is_employee, is_verified, is_premium, is_admin, is_banned)
        )

print("\nПовний доступ (всі 4 секції):", full_access_count)
print("Premium без Base:", premium_without_base)

# Повний доступ = Base + Premium + Admin + Secret одночасно
# Аналіз таблиці істинності (32 комбінації) показав:
# Повний доступ існує лише в 1 випадку:
# is_employee = True
# is_verified = True
# is_premium  = True
# is_admin    = True
# is_banned   = False

# Причина:
# - всі рівні доступу вимагають верифікації
# - жоден рівень не доступний заблокованому користувачу
# - Admin та Secret вимагають прав адміністратора

# Випадок Premium без Base:
# Така комбінація існує, наприклад:
# is_employee = False
# is_verified = True
# is_premium  = True
# is_admin    = False
# is_banned   = False

# Пояснення:
# Base вимагає обов’язково is_employee == True,
# тоді як Premium дозволяє доступ через преміумпідписку
# навіть без статусу співробітника.
