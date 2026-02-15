# main.py - Главен скрипт за работа с Excel и база данни
# Автор: Junior Developer
# Дата: 2024

import pandas as pd
from supabase import create_client, Client
import config

# Функция за свързване с базата данни
def connect_to_database():
    """
    Функция която се свързва с Supabase базата данни
    Връща: supabase клиент
    """
    print("🔌 Свързване с базата данни...")
    supabase = create_client(config.SUPABASE_URL, config.SUPABASE_KEY)
    print("✓ Успешно свързване!")
    return supabase

# Функция за четене на Excel файл
def read_excel_file():
    """
    Функция която чете Excel файла
    Връща: DataFrame с данни
    """
    print(f"📖 Четене на файл '{config.EXCEL_FILE}'...")
    df = pd.read_excel(config.EXCEL_FILE)
    print(f"✓ Прочетени {len(df)} реда!")
    return df

# Функция за качване на данни в базата данни
def upload_to_database(supabase, df):
    """
    Функция която качва данните от Excel в базата данни
    Параметри:
    - supabase: клиент за връзка с базата данни
    - df: DataFrame с данни
    """
    print(f"📤 Качване на данни в таблица '{config.TABLE_NAME}'...")

    # Преобразуваме DataFrame в списък от речници
    records = df.to_dict('records')

    # Обработваме всеки запис
    success_count = 0
    error_count = 0

    for i, record in enumerate(records, 1):
        try:
            # Подготовка на данните
            data = {
                "name": record["Име"],
                "department": record["Отдел"],
                "salary": int(record["Заплата"]),
                "city": record["Град"],
                "hire_date": record["Дата на назначаване"],
                "email": record["Имейл"],
                "phone": record["Телефон"]
            }

            # Качване в базата данни
            result = supabase.table(config.TABLE_NAME).insert(data).execute()
            success_count += 1
            print(f"  ✓ Запис {i}/{len(records)} - {record['Име']}")

        except Exception as e:
            error_count += 1
            print(f"  ✗ Грешка при запис {i}: {e}")

    print(f"\n✓ Завършено! Качени {success_count} записа, {error_count} грешки")

# Функция за показване на данни от базата данни
def show_database_data(supabase):
    """
    Функция която показва всички данни от базата данни
    Параметри:
    - supabase: клиент за връзка с базата данни
    """
    print(f"\n📊 Извличане на данни от таблица '{config.TABLE_NAME}'...")

    try:
        # Извличане на всички данни
        response = supabase.table(config.TABLE_NAME).select("*").execute()
        data = response.data

        print(f"✓ Намерени {len(data)} записа\n")

        # Показване на първите 5 записа
        print("=" * 80)
        print("ПЪРВИ 5 ЗАПИСА ОТ БАЗАТА ДАННИ:")
        print("=" * 80)

        for i, record in enumerate(data[:5], 1):
            print(f"\n📋 Запис #{i}:")
            print(f"   Име: {record['name']}")
            print(f"   Отдел: {record['department']}")
            print(f"   Заплата: {record['salary']} лв.")
            print(f"   Град: {record['city']}")
            print(f"   Email: {record['email']}")

        print("\n" + "=" * 80)

    except Exception as e:
        print(f"✗ Грешка при извличане на данни: {e}")

# Главна функция
def main():
    """
    Главната функция на програмата
    """
    print("\n" + "=" * 80)
    print("СИСТЕМА ЗА ОБРАБОТКА НА ДАННИ ЗА СЛУЖИТЕЛИ")
    print("=" * 80 + "\n")

    # Стъпка 1: Свързване с базата данни
    supabase = connect_to_database()

    # Стъпка 2: Четене на Excel файл
    df = read_excel_file()

    # Стъпка 3: Качване на данни
    upload_to_database(supabase, df)

    # Стъпка 4: Показване на данни
    show_database_data(supabase)

    print("\n✓ Програмата завърши успешно!\n")

# Стартиране на програмата
if __name__ == "__main__":
    main()
