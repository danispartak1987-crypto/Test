# show_stats.py - Скрипт за показване на статистики
# Показва статистики за данните в базата данни

from supabase import create_client
import config

def show_statistics():
    """
    Функция която показва статистики за служителите
    """
    print("\n" + "=" * 80)
    print("СТАТИСТИКИ ЗА СЛУЖИТЕЛИ")
    print("=" * 80 + "\n")

    # Свързване с базата данни
    print("🔌 Свързване с базата данни...")
    supabase = create_client(config.SUPABASE_URL, config.SUPABASE_KEY)

    # Извличане на всички данни
    response = supabase.table(config.TABLE_NAME).select("*").execute()
    employees = response.data

    if not employees:
        print("❌ Няма данни в базата данни!")
        return

    print(f"✓ Намерени {len(employees)} служителя\n")

    # 1. Брой служители по отдели
    print("📊 БРОЙ СЛУЖИТЕЛИ ПО ОТДЕЛИ:")
    print("-" * 40)
    departments = {}
    for emp in employees:
        dept = emp['department']
        departments[dept] = departments.get(dept, 0) + 1

    for dept, count in sorted(departments.items()):
        print(f"   {dept}: {count} служителя")

    # 2. Средна заплата
    print("\n💰 ЗАПЛАТИ:")
    print("-" * 40)
    salaries = [emp['salary'] for emp in employees]
    avg_salary = sum(salaries) / len(salaries)
    min_salary = min(salaries)
    max_salary = max(salaries)
    print(f"   Средна заплата: {avg_salary:.2f} лв.")
    print(f"   Минимална заплата: {min_salary} лв.")
    print(f"   Максимална заплата: {max_salary} лв.")

    # 3. Брой служители по градове
    print("\n🏙️  БРОЙ СЛУЖИТЕЛИ ПО ГРАДОВЕ:")
    print("-" * 40)
    cities = {}
    for emp in employees:
        city = emp['city']
        cities[city] = cities.get(city, 0) + 1

    for city, count in sorted(cities.items(), key=lambda x: x[1], reverse=True):
        print(f"   {city}: {count} служителя")

    # 4. Топ 5 най-високоплатени
    print("\n⭐ ТОП 5 НАЙ-ВИСОКОПЛАТЕНИ СЛУЖИТЕЛИ:")
    print("-" * 40)
    sorted_employees = sorted(employees, key=lambda x: x['salary'], reverse=True)
    for i, emp in enumerate(sorted_employees[:5], 1):
        print(f"   {i}. {emp['name']} - {emp['salary']} лв. ({emp['department']})")

    print("\n" + "=" * 80 + "\n")

# Стартиране на скрипта
if __name__ == "__main__":
    show_statistics()
