/*
  # Поправка на RLS политиките за таблица employees

  1. Премахване на старите политики
  2. Добавяне на нови, по-разрешителни политики за учебни цели
    - Позволяване на анонимни потребители да четат, добавят, актуализират и изтриват записи
    - Подходящо за учебни и демонстрационни проекти
*/

-- Изтриване на старите политики
DROP POLICY IF EXISTS "Everyone can read employees" ON employees;
DROP POLICY IF EXISTS "Authenticated users can insert employees" ON employees;
DROP POLICY IF EXISTS "Authenticated users can update employees" ON employees;
DROP POLICY IF EXISTS "Authenticated users can delete employees" ON employees;

-- Нови политики за учебни цели
-- Политика за четене - всички (включително анонимни) могат да четат
CREATE POLICY "Public read access"
  ON employees
  FOR SELECT
  TO anon, authenticated
  USING (true);

-- Политика за вмъкване - всички (включително анонимни) могат да вмъкват
CREATE POLICY "Public insert access"
  ON employees
  FOR INSERT
  TO anon, authenticated
  WITH CHECK (true);

-- Политика за актуализация - всички могат да актуализират
CREATE POLICY "Public update access"
  ON employees
  FOR UPDATE
  TO anon, authenticated
  USING (true)
  WITH CHECK (true);

-- Политика за изтриване - всички могат да изтриват
CREATE POLICY "Public delete access"
  ON employees
  FOR DELETE
  TO anon, authenticated
  USING (true);
