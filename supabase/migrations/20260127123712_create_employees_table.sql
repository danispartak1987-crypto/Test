/*
  # Създаване на таблица за служители

  1. Нова таблица
    - `employees` (служители)
      - `id` (bigint, primary key, auto-increment) - уникален идентификатор
      - `name` (text) - име на служител
      - `department` (text) - отдел
      - `salary` (integer) - заплата
      - `city` (text) - град
      - `hire_date` (date) - дата на назначаване
      - `email` (text) - имейл адрес
      - `phone` (text) - телефонен номер
      - `created_at` (timestamptz) - дата на създаване на записа

  2. Сигурност
    - Активиране на RLS за таблицата `employees`
    - Добавяне на политика за четене на всички потребители
    - Добавяне на политика за вмъкване за удостоверени потребители
    - Добавяне на политика за актуализация за удостоверени потребители
    - Добавяне на политика за изтриване за удостоверени потребители
*/

-- Създаване на таблица за служители
CREATE TABLE IF NOT EXISTS employees (
  id bigserial PRIMARY KEY,
  name text NOT NULL,
  department text NOT NULL,
  salary integer NOT NULL DEFAULT 0,
  city text NOT NULL,
  hire_date date NOT NULL,
  email text NOT NULL,
  phone text NOT NULL,
  created_at timestamptz DEFAULT now()
);

-- Активиране на Row Level Security
ALTER TABLE employees ENABLE ROW LEVEL SECURITY;

-- Политика за четене - всички могат да четат данни
CREATE POLICY "Everyone can read employees"
  ON employees
  FOR SELECT
  TO authenticated, anon
  USING (true);

-- Политика за вмъкване - само удостоверени потребители
CREATE POLICY "Authenticated users can insert employees"
  ON employees
  FOR INSERT
  TO authenticated
  WITH CHECK (true);

-- Политика за актуализация - само удостоверени потребители
CREATE POLICY "Authenticated users can update employees"
  ON employees
  FOR UPDATE
  TO authenticated
  USING (true)
  WITH CHECK (true);

-- Политика за изтриване - само удостоверени потребители
CREATE POLICY "Authenticated users can delete employees"
  ON employees
  FOR DELETE
  TO authenticated
  USING (true);
