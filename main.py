import json
import os

# База данных тем
TOPICS_DB = [
    {
        "id": 1,
        "title": "Разработка веб-приложения для онлайн-образования",
        "description": "Создание платформы для проведения вебинаров и курсов",
        "category": "Веб-разработка",
        "difficulty": "Средняя",
        "examples": "Аналог: Stepik, Coursera",
        "skills": ["Python", "Django", "HTML", "CSS"]
    },
    {
        "id": 2,
        "title": "Анализ данных с использованием машинного обучения",
        "description": "Применение ML для прогнозирования продаж",
        "category": "Data Science",
        "difficulty": "Высокая",
        "examples": "Анализ данных в retail",
        "skills": ["Python", "Pandas", "Scikit-learn"]
    },
    {
        "id": 3,
        "title": "Мобильное приложение для фитнес-трекера",
        "description": "Разработка приложения для отслеживания физической активности",
        "category": "Мобильная разработка",
        "difficulty": "Средняя",
        "examples": "Аналог: Strava",
        "skills": ["Kotlin", "Android", "Firebase"]
    },
    {
        "id": 4,
        "title": "Разработка чат-бота для технической поддержки",
        "description": "Создание бота на основе ИИ для ответов на вопросы пользователей",
        "category": "Искусственный интеллект",
        "difficulty": "Высокая",
        "examples": "Чат-боты в Telegram",
        "skills": ["Python", "NLP", "Dialogflow"]
    },
    {
        "id": 5,
        "title": "Сайт-портфолио для фрилансера",
        "description": "Разработка современного сайта для демонстрации работ",
        "category": "Веб-разработка",
        "difficulty": "Низкая",
        "examples": "Персональные сайты дизайнеров",
        "skills": ["HTML", "CSS", "JavaScript"]
    },
    {
        "id": 6,
        "title": "Автоматизация учёта товаров в магазине",
        "description": "Создание системы для управления складом и продажами",
        "category": "Автоматизация",
        "difficulty": "Средняя",
        "examples": "1С, Excel",
        "skills": ["Python", "SQL", "Tkinter"]
    },
    {
        "id": 7,
        "title": "Прогнозирование цен на недвижимость",
        "description": "Модель для предсказания стоимости жилья на основе данных",
        "category": "Data Science",
        "difficulty": "Высокая",
        "examples": "Анализ рынка недвижимости",
        "skills": ["Python", "Pandas", "Scikit-learn"]
    },
    {
        "id": 8,
        "title": "Создание браузерного расширения для блокировки рекламы",
        "description": "Разработка расширения для Chrome с фильтрацией рекламы",
        "category": "Веб-разработка",
        "difficulty": "Средняя",
        "examples": "AdBlock",
        "skills": ["JavaScript", "HTML", "CSS"]
    }
]

# Хранилище для выбранной темы
selected_topic = None
user_data = {}
questions = []


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def show_menu():
    print("\n" + "="*50)
    print("         🎓 ПОДБОР ТЕМЫ ДЛЯ ВКР")
    print("="*50)
    print("1. Заполнить анкету")
    print("2. Посмотреть рекомендованные темы")
    print("3. Открыть карточку темы")
    print("4. Задать вопрос преподавателю (анонимно)")
    print("5. Выбрать тему")
    print("6. Моя выбранная тема")
    print("7. Выйти")
    print("="*50)


def fill_questionnaire():
    global user_data
    print("\n--- АНКЕТА ---")
    user_data["specialty"] = input("Ваша специальность: ")
    user_data["interests"] = input("Какие темы вам интересны? (через запятую): ")
    user_data["past_courses"] = input("Какие курсовые вы уже писали? ")
    user_data["future_job"] = input("Кем планируете работать? ")
    print("\n✅ Анкета сохранена!")


def get_recommendations():
    if not user_data:
        print("\n⚠️ Сначала заполните анкету (пункт 1)")
        return []

    # Простой алгоритм: ищем совпадения по интересам и навыкам
    interests = user_data.get("interests", "").lower().split(",")
    recommended = []

    for topic in TOPICS_DB:
        score = 0
        topic_lower = topic["title"].lower() + " " + topic["description"].lower()
        for interest in interests:
            interest = interest.strip()
            if interest and interest in topic_lower:
                score += 1
        if score > 0:
            recommended.append((topic, score))

    recommended.sort(key=lambda x: x[1], reverse=True)
    return [topic for topic, score in recommended[:5]]


def show_topics():
    recommendations = get_recommendations()
    if not recommendations:
        print("\n⚠️ Нет подходящих тем. Попробуйте изменить интересы в анкете.")
        return

    print("\n--- РЕКОМЕНДОВАННЫЕ ТЕМЫ ---")
    for i, topic in enumerate(recommendations, 1):
        print(f"{i}. {topic['title']} (Сложность: {topic['difficulty']})")
        print(f"   {topic['description'][:60]}...")
        print()


def show_topic_card():
    recommendations = get_recommendations()
    if not recommendations:
        print("\n⚠️ Сначала посмотрите список тем (пункт 2)")
        return

    try:
        choice = int(input("Введите номер темы для просмотра: ")) - 1
        if 0 <= choice < len(recommendations):
            topic = recommendations[choice]
            print("\n" + "="*50)
            print(f"📌 ТЕМА: {topic['title']}")
            print("="*50)
            print(f"Описание: {topic['description']}")
            print(f"Категория: {topic['category']}")
            print(f"Сложность: {topic['difficulty']}")
            print(f"Примеры: {topic['examples']}")
            print(f"Навыки: {', '.join(topic['skills'])}")
            print("="*50)
        else:
            print("❌ Неверный номер")
    except ValueError:
        print("❌ Введите число")


def ask_question():
    print("\n--- АНОНИМНЫЙ ВОПРОС ПРЕПОДАВАТЕЛЮ ---")
    print("(Ваш вопрос будет отправлен анонимно, преподаватель не увидит ваше имя)")
    question = input("Ваш вопрос: ")
    if question.strip():
        questions.append(question)
        print("✅ Вопрос отправлен! Ответ придёт в течение 2 дней.")
    else:
        print("❌ Вопрос не может быть пустым")


def choose_topic():
    global selected_topic
    recommendations = get_recommendations()
    if not recommendations:
        print("\n⚠️ Нет подходящих тем. Сначала получите рекомендации.")
        return

    try:
        choice = int(input("Введите номер темы для выбора: ")) - 1
        if 0 <= choice < len(recommendations):
            selected_topic = recommendations[choice]
            print(f"\n✅ Тема выбрана!")
            print(f"   «{selected_topic['title']}»")
            print("   Отправлена на утверждение преподавателю.")
        else:
            print("❌ Неверный номер")
    except ValueError:
        print("❌ Введите число")


def show_selected():
    if selected_topic:
        print("\n--- ВАША ТЕМА ---")
        print(f"📌 {selected_topic['title']}")
        print(f"   Статус: На утверждении")
        print(f"   Описание: {selected_topic['description'][:80]}...")
    else:
        print("\n⚠️ Вы ещё не выбрали тему.")


def main():
    clear_screen()
    print("Добро пожаловать в сервис подбора тем для ВКР!")

    while True:
        show_menu()
        choice = input("Выберите действие: ")

        if choice == "1":
            fill_questionnaire()
        elif choice == "2":
            show_topics()
        elif choice == "3":
            show_topic_card()
        elif choice == "4":
            ask_question()
        elif choice == "5":
            choose_topic()
        elif choice == "6":
            show_selected()
        elif choice == "7":
            print("\nДо свидания! Удачи в работе над ВКР!")
            break
        else:
            print("\n❌ Неверный выбор. Попробуйте снова.")

        input("\nНажмите Enter, чтобы продолжить...")
        clear_screen()


if __name__ == "__main__":
    main()