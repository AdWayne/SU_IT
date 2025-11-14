from django.core.management.base import BaseCommand
from learning.models import ProgrammingLanguage, Lesson, Quiz


class Command(BaseCommand):
    help = 'Заполняет базу данных примерами языков программирования, уроков и тестов'

    def handle(self, *args, **kwargs):
        self.stdout.write('Начинаю заполнение базы данных...')

        # Очистка существующих данных (опционально)
        # ProgrammingLanguage.objects.all().delete()

        # Python
        python = ProgrammingLanguage.objects.create(
            name='Python',
            description='Python - это высокоуровневый язык программирования общего назначения. Его философия дизайна подчёркивает читаемость кода, а синтаксис позволяет программистам выражать концепции в меньшем количестве строк, чем в других языках.',
            difficulty='beginner',
            icon='🐍'
        )

        lesson1 = Lesson.objects.create(
            language=python,
            title='Введение в Python',
            order=1,
            content='''Python был создан Гвидо ван Россумом и впервые выпущен в 1991 году. 

Преимущества Python:
- Простой и понятный синтаксис
- Обширная стандартная библиотека
- Кросс-платформенность
- Активное сообщество
- Широкое применение: веб-разработка, data science, машинное обучение, автоматизация

Python используется в таких компаниях как Google, Netflix, Instagram, Spotify и многих других.''',
            code_example='''# Первая программа на Python
print("Hello, World!")

# Переменные
name = "Студент"
age = 20

# Вывод с форматированием
print(f"Меня зовут {name}, мне {age} лет")'''
        )

        Quiz.objects.create(
            lesson=lesson1,
            question='Кто создал язык программирования Python?',
            option_a='Линус Торвальдс',
            option_b='Гвидо ван Россум',
            option_c='Деннис Ритчи',
            option_d='Джеймс Гослинг',
            correct_answer='B'
        )

        Quiz.objects.create(
            lesson=lesson1,
            question='В каком году был впервые выпущен Python?',
            option_a='1985',
            option_b='1991',
            option_c='1995',
            option_d='2000',
            correct_answer='B'
        )

        lesson2 = Lesson.objects.create(
            language=python,
            title='Типы данных и переменные',
            order=2,
            content='''В Python существует несколько базовых типов данных:

1. Числа (int, float)
2. Строки (str)
3. Булевы значения (bool)
4. Списки (list)
5. Кортежи (tuple)
6. Словари (dict)

Python использует динамическую типизацию - вам не нужно явно указывать тип переменной.''',
            code_example='''# Целые числа
age = 25

# Дробные числа
price = 19.99

# Строки
name = "Python"

# Булевы значения
is_active = True

# Списки
numbers = [1, 2, 3, 4, 5]

# Словари
person = {"name": "Иван", "age": 30}

print(type(age))     # <class 'int'>
print(type(price))   # <class 'float'>
print(type(name))    # <class 'str'>'''
        )

        Quiz.objects.create(
            lesson=lesson2,
            question='Какой тип данных используется для хранения текста?',
            option_a='int',
            option_b='float',
            option_c='str',
            option_d='bool',
            correct_answer='C'
        )

        # JavaScript
        javascript = ProgrammingLanguage.objects.create(
            name='JavaScript',
            description='JavaScript - это высокоуровневый, интерпретируемый язык программирования, который является одной из основных технологий World Wide Web. JavaScript позволяет создавать интерактивные веб-страницы.',
            difficulty='beginner',
            icon='⚡'
        )

        js_lesson1 = Lesson.objects.create(
            language=javascript,
            title='Основы JavaScript',
            order=1,
            content='''JavaScript был создан Бренданом Айком в 1995 году всего за 10 дней!

Где используется JavaScript:
- Веб-разработка (фронтенд и бэкенд)
- Мобильные приложения (React Native)
- Десктопные приложения (Electron)
- Игры и 3D графика
- IoT устройства

JavaScript работает во всех современных браузерах без необходимости установки дополнительного ПО.''',
            code_example='''// Вывод в консоль
console.log("Hello, JavaScript!");

// Переменные
let name = "JavaScript";
const year = 1995;

// Функции
function greet(name) {
    return `Привет, ${name}!`;
}

console.log(greet("Мир"));'''
        )

        Quiz.objects.create(
            lesson=js_lesson1,
            question='Кто создал JavaScript?',
            option_a='Брендан Айк',
            option_b='Билл Гейтс',
            option_c='Марк Цукерберг',
            option_d='Стив Джобс',
            correct_answer='A'
        )

        # Java
        java = ProgrammingLanguage.objects.create(
            name='Java',
            description='Java - это объектно-ориентированный язык программирования, разработанный компанией Sun Microsystems. Java работает на принципе "написано однажды, работает везде" благодаря виртуальной машине Java (JVM).',
            difficulty='intermediate',
            icon='☕'
        )

        java_lesson1 = Lesson.objects.create(
            language=java,
            title='Введение в Java',
            order=1,
            content='''Java был создан Джеймсом Гослингом в 1995 году в компании Sun Microsystems.

Ключевые особенности Java:
- Платформенная независимость (JVM)
- Объектно-ориентированный подход
- Автоматическое управление памятью (сборка мусора)
- Строгая типизация
- Многопоточность

Java используется для:
- Корпоративные приложения
- Android приложения
- Веб-серверы
- Встроенные системы''',
            code_example='''public class HelloWorld {
    public static void main(String[] args) {
        // Вывод текста
        System.out.println("Hello, Java!");

        // Переменные
        String name = "Java";
        int year = 1995;

        // Вывод с переменными
        System.out.println("Язык: " + name);
        System.out.println("Год: " + year);
    }
}'''
        )

        Quiz.objects.create(
            lesson=java_lesson1,
            question='Что такое JVM?',
            option_a='Java Virtual Machine',
            option_b='Java Variable Method',
            option_c='Java Version Manager',
            option_d='Java Visual Mode',
            correct_answer='A'
        )

        # C++
        cpp = ProgrammingLanguage.objects.create(
            name='C++',
            description='C++ - это компилируемый, статически типизированный язык программирования общего назначения. Он был разработан как расширение языка C с поддержкой объектно-ориентированного программирования.',
            difficulty='advanced',
            icon='⚙️'
        )

        cpp_lesson1 = Lesson.objects.create(
            language=cpp,
            title='Основы C++',
            order=1,
            content='''C++ был создан Бьёрном Страуструпом в 1983 году как расширение языка C.

Преимущества C++:
- Высокая производительность
- Низкоуровневый доступ к памяти
- Объектно-ориентированное программирование
- Шаблоны и обобщённое программирование
- Широкое применение в системном ПО

C++ используется в:
- Операционные системы
- Игровые движки
- Высоконагруженные системы
- Embedded системы
- Драйверы устройств''',
            code_example='''#include <iostream>
#include <string>

int main() {
    // Вывод текста
    std::cout << "Hello, C++!" << std::endl;

    // Переменные
    std::string name = "C++";
    int year = 1983;

    // Вывод переменных
    std::cout << "Язык: " << name << std::endl;
    std::cout << "Год: " << year << std::endl;

    return 0;
}'''
        )

        Quiz.objects.create(
            lesson=cpp_lesson1,
            question='Кто создал язык C++?',
            option_a='Деннис Ритчи',
            option_b='Бьёрн Страуструп',
            option_c='Кен Томпсон',
            option_d='Линус Торвальдс',
            correct_answer='B'
        )

        # Ruby
        ruby = ProgrammingLanguage.objects.create(
            name='Ruby',
            description='Ruby - это динамический, интерпретируемый язык программирования с элегантным синтаксисом. Особенно популярен благодаря фреймворку Ruby on Rails для веб-разработки.',
            difficulty='beginner',
            icon='💎'
        )

        ruby_lesson1 = Lesson.objects.create(
            language=ruby,
            title='Знакомство с Ruby',
            order=1,
            content='''Ruby был создан Юкихиро Мацумото (Matz) в 1995 году в Японии.

Философия Ruby: "Ruby создан, чтобы сделать программистов счастливыми"

Особенности Ruby:
- Чистый объектно-ориентированный подход
- Гибкий и выразительный синтаксис
- Мощные возможности метапрограммирования
- Активное сообщество
- Фреймворк Ruby on Rails

Ruby используется для:
- Веб-приложения (Ruby on Rails)
- Автоматизация и скрипты
- DevOps инструменты
- Прототипирование''',
            code_example='''# Вывод текста
puts "Hello, Ruby!"

# Переменные
name = "Ruby"
year = 1995

# Вывод с интерполяцией
puts "Язык: #{name}"
puts "Год: #{year}"

# Методы
def greet(name)
  "Привет, #{name}!"
end

puts greet("Мир")'''
        )

        Quiz.objects.create(
            lesson=ruby_lesson1,
            question='Кто создал язык Ruby?',
            option_a='Юкихиро Мацумото',
            option_b='Дэвид Хейнемейер Ханссон',
            option_c='Гвидо ван Россум',
            option_d='Ларри Уолл',
            correct_answer='A'
        )

        # Go
        go = ProgrammingLanguage.objects.create(
            name='Go',
            description='Go (или Golang) - это статически типизированный компилируемый язык программирования, разработанный в Google. Создан для построения простых, надёжных и эффективных программ.',
            difficulty='intermediate',
            icon='🔵'
        )

        go_lesson1 = Lesson.objects.create(
            language=go,
            title='Введение в Go',
            order=1,
            content='''Go был создан в Google в 2009 году командой разработчиков: Робертом Гризмером, Робом Пайком и Кеном Томпсоном.

Ключевые особенности Go:
- Простой и понятный синтаксис
- Быстрая компиляция
- Встроенная поддержка многопоточности (goroutines)
- Сборка мусора
- Статическая типизация

Go используется для:
- Микросервисы
- Облачные приложения
- Системное программирование
- DevOps инструменты (Docker, Kubernetes)''',
            code_example='''package main

import "fmt"

func main() {
    // Вывод текста
    fmt.Println("Hello, Go!")

    // Переменные
    name := "Go"
    year := 2009

    // Вывод с форматированием
    fmt.Printf("Язык: %s\\n", name)
    fmt.Printf("Год: %d\\n", year)
}'''
        )

        Quiz.objects.create(
            lesson=go_lesson1,
            question='В какой компании был создан Go?',
            option_a='Microsoft',
            option_b='Apple',
            option_c='Google',
            option_d='Facebook',
            correct_answer='C'
        )

        self.stdout.write(self.style.SUCCESS('✓ Успешно создано:'))
        self.stdout.write(f'  - {ProgrammingLanguage.objects.count()} языков программирования')
        self.stdout.write(f'  - {Lesson.objects.count()} уроков')
        self.stdout.write(f'  - {Quiz.objects.count()} тестов')
        self.stdout.write(self.style.SUCCESS('Данные успешно добавлены!'))


# ============================================
# ИНСТРУКЦИИ ПО УСТАНОВКЕ И ЗАПУСКУ
# ============================================

"""
1. Создайте виртуальное окружение и активируйте его:
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows

2. Установите Django:
   pip install django

3. Создайте проект Django:
   django-admin startproject sunit_project
   cd sunit_project

4. Создайте приложение:
   python manage.py startapp learning

5. Скопируйте код из этого файла в соответствующие файлы проекта

6. Выполните миграции:
   python manage.py makemigrations
   python manage.py migrate

7. Создайте суперпользователя:
   python manage.py createsuperuser

8. Заполните базу данных примерами:
   python manage.py populate_data

9. Запустите сервер:
   python manage.py runserver

10. Откройте браузер:
   - Главная страница: http://127.0.0.1:8000/
   - Админ-панель: http://127.0.0.1:8000/admin/

АВТОМАТИЧЕСКОЕ ЗАПОЛНЕНИЕ ДАННЫХ:

После выполнения команды 'python manage.py populate_data' в базе данных появятся:

📚 6 языков программирования:
1. Python 🐍 - Начальный уровень
2. JavaScript ⚡ - Начальный уровень  
3. Java ☕ - Средний уровень
4. C++ ⚙️ - Продвинутый уровень
5. Ruby 💎 - Начальный уровень
6. Go 🔵 - Средний уровень

Каждый язык содержит:
✓ Подробное описание
✓ Уроки с теорией
✓ Примеры кода
✓ Интерактивные тесты

ДОПОЛНИТЕЛЬНОЕ ЗАПОЛНЕНИЕ ЧЕРЕЗ АДМИНКУ:

Если хотите добавить больше контента:
    - Языки программирования
    - Уроки
    - Тесты

ПРИМЕРЫ ДАННЫХ ДЛЯ ЗАПОЛНЕНИЯ:

Язык программирования: Python
- Иконка: 🐍
- Сложность: Начальный
- Описание: Python - это высокоуровневый язык программирования общего назначения с простым синтаксисом

Урок 1: Введение в Python
- Порядок: 1
- Содержание: Python был создан Гвидо ван Россумом в 1991 году. Это интерпретируемый язык с динамической типизацией.
- Пример кода:
print("Hello, World!")
name = "Студент"
print(f"Привет, {name}!")

Тест:
- Вопрос: Кто создал язык Python?
- A: Линус Торвальдс
- B: Гвидо ван Россум (правильный)
- C: Деннис Ритчи
- D: Джеймс Гослинг

ФУНКЦИИ ПРИЛОЖЕНИЯ:
✓ Список языков программирования
✓ Уроки с теорией и примерами кода
✓ Интерактивные тесты
✓ Отслеживание прогресса пользователя
✓ Адаптивный дизайн
✓ Админ-панель для управления контентом
✓ Без JavaScript (чистый Django + HTML + CSS)
"""