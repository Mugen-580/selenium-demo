markdown
# Selenium Demo: Автотест для python.org

Простой автотест на Python с использованием Selenium WebDriver.

## Что делает скрипт

- Открывает сайт https://www.python.org
- Проверяет, что заголовок страницы содержит "Python"
- Ждёт 5 секунд и закрывает браузер

## Как запустить

1. Установить Python 3.7+  
2. Установить зависимости:
   pip install selenium

3. Скачать [chromedriver](https://chromedriver.chromium.org/downloads) под свою версию Chrome и положить его в папку с проектом (или добавить в PATH)
4. Запустить скрипт:
   
 python test_python_org.py