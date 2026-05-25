Лабораторная работа 1 — каталог книг

Запуск:

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

- Сайт: http://127.0.0.1:8000/
- Админка: http://127.0.0.1:8000/admin/ — логин суперпользователя, раздел Книги

Книги добавляют и удаляют только в админке (кнопки «Добавить», «Изменить», «Удалить»).

Файлы с кодом 

`books/models.py` модель Book
`books/admin.py` книги в админке 
`books/views.py` отдаёт список на страницу 

Остальное — шаблоны (`templates/`) и маленький `templatetags/book_extras.py` (мои теги/фильтры)

Встроенные: `for`, `if`, `url`, фильтры `default`, `title`.  
Свои: фильтры `price_rub`, `year_text`, `stock_label`; теги `books_total`, `page_title`, `in_stock`.

![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)