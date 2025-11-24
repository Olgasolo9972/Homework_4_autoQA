# Homework 5 (Auto QA): Selenium WebDriver Tests

Этот репозиторий содержит автоматизированные тесты с использованием **Selenium WebDriver** и **pytest**.

## Содержание тестов

1. **Проверка изменения текста кнопки**  
   - Сайт: [Text Input Demo](http://uitestingplayground.com/textinput)  
   - Шаги теста:
     1. Ввод текста в поле.
     2. Клик на кнопку.
     3. Проверка, что текст кнопки обновился на введенный.

2. **Проверка атрибута `alt` у третьего изображения**  
   - Сайт: [Loading Images](https://bonigarcia.dev/selenium-webdriver-java/loading-images.html)  
   - Шаги теста:
     1. Дождаться загрузки всех изображений.
     2. Проверить значение атрибута `alt` у третьего изображения (должно быть `award`).
