# Task 2: Word Frequency Analysis using MapReduce

## Опис завдання

Цей Python-скрипт завантажує текст із заданої URL-адреси, аналізує частоту використання слів у тексті за допомогою парадигми MapReduce та візуалізує топ-слова з найвищою частотою використання.

## Функціональність

- **Завантаження тексту**: Підтримує як звичайний текст, так і HTML-сторінки
- **MapReduce аналіз**: Використовує парадигму MapReduce для ефективного аналізу
- **Багатопотоковість**: Обробка тексту в паралельних потоках для підвищення продуктивності
- **Фільтрація слів**: Видаляє загальновживані слова та короткі слова
- **Візуалізація**: Створює горизонтальну діаграму топ-слів за частотою

## Встановлення залежностей

```bash
pip install -r requirements.txt
```

## Використання

### Запуск скрипта

```bash
python word_frequency_analyzer.py
```

### Приклад роботи

1. Запустіть скрипт
2. Введіть URL для аналізу або натисніть Enter для використання URL за замовчуванням
3. Скрипт автоматично:
   - Завантажить текст
   - Проаналізує частоту слів
   - Відфільтрує загальновживані слова
   - Покаже топ-10 найчастіше вживаних слів
   - Створить візуалізацію

## Архітектура MapReduce

### Map Phase
- Розбиває текст на частини
- Обробляє кожну частину в окремому потоці
- Видаляє зайві символи та розбиває на слова
- Повертає пари (слово, 1)

### Reduce Phase
- Агрегує результати з Map Phase
- Підраховує загальну кількість кожного слова
- Повертає словник з частотою слів

## Структура коду

```
word_frequency_analyzer.py
├── class MapReduce
│   ├── __init__() - ініціалізація з кількістю потоків
│   ├── map_function() - функція мапінгу
│   ├── reduce_function() - функція редукції
│   └── process_text() - основний метод обробки
├── download_text_from_url() - завантаження тексту
├── clean_text() - очищення тексту
├── filter_common_words() - фільтрація загальновживаних слів
├── visualize_top_words() - створення графіка
└── main() - головна функція
```

## Налаштування

### Кількість потоків
```python
mapreduce = MapReduce(num_workers=4)  # Змініть на потрібну кількість
```

### Фільтрація слів
```python
filtered_counts = filter_common_words(
    word_counts, 
    min_length=3,  # Мінімальна довжина слова
    exclude_words=custom_exclude_set  # Власний набір слів для виключення
)
```

### Кількість слів для візуалізації
```python
visualize_top_words(filtered_counts, top_n=15)  # Показати топ-15 слів
```

## Приклади URL для тестування

- **Проект Гутенберг**: `https://www.gutenberg.org/files/1342/1342-0.txt` (Pride and Prejudice)
- **Вікіпедія**: `https://en.wikipedia.org/wiki/Python_(programming_language)`
- **Новини**: `https://www.bbc.com/news`
- **Блоги**: `https://medium.com/`

## Вимоги

- Python 3.7+
- requests - для HTTP-запитів
- matplotlib - для візуалізації
- beautifulsoup4 - для парсингу HTML
- lxml - для швидкого парсингу

## Особливості реалізації

1. **Багатопотоковість**: Використання ThreadPoolExecutor для паралельної обробки
2. **Обробка помилок**: Комплексна обробка помилок мережі та парсингу
3. **Гнучкість**: Підтримка різних типів контенту (HTML, текст)
4. **Продуктивність**: Оптимізована обробка великих текстів
5. **PEP 8**: Код відповідає стандартам Python

## Вихідні дані

### Консольний вивід
```
Word Frequency Analyzer using MapReduce
==================================================
Enter URL to analyze (or press Enter for default: https://www.gutenberg.org/files/1342/1342-0.txt): 
Using default URL: https://www.gutenberg.org/files/1342/1342-0.txt

Downloading text from: https://www.gutenberg.org/files/1342/1342-0.txt
Download completed in 2.45 seconds
Text length: 704,158 characters
Cleaned text length: 704,158 characters

Analyzing word frequency using MapReduce...
Analysis completed in 1.23 seconds
Total unique words found: 15,432
Words after filtering: 8,945

Top 10 most frequent words:
------------------------------
 1. elizabeth       :    635
 2. darcy          :    417
 3. bennet         :    323
 4. jane           :    287
 5. bingley        :    245
 6. wickham        :    198
 7. collins        :    187
 8. gardiner       :    156
 9. lydia          :    142
10. longbourn      :    138

Generating visualization...
Total execution time: 3.68 seconds
```

### Візуалізація
Створюється горизонтальна діаграма з топ-10 найчастіше вживаних слів, подібна до прикладу в завданні.

## Ліцензія

Цей проект створено для навчальних цілей в рамках курсу GOIT.
