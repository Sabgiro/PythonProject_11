from flask import Flask, render_template, request   # Flask -- создает приложение, render_template -- загружвет HTML файл из templates
from requests_hh import search_github
import os
import requests
app = Flask(__name__)

@app.route('/')                                 # когда браузер запрашивает корневой адрес сайта /, Flask вызывает функцию home(
def home():
    return render_template('index.html')        # находит шаблон в папке templates, подготавливает из него HTML и возвращает его браузеру

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/contacts')
def contacts():
    return render_template('contacts.html')

@app.route('/hh_founder')
def hh_founder():
    return render_template('hh_founder.html')

@app.route('/search', methods=['POST'])    # при запросе /search отправленным методом post, вызываем функцию search
def search():
    keyword = request.form.get('keyword')       # получаем значение из поля name='keyword' (eval)
    language = request.form.get('language')     # получаем значение из поля name='language' (python)
    search_query = f'{keyword} language:{language}' # передаем значения для поиска слова
    results = search_github(keyword, language)
    return render_template('results.html', results=results)


if __name__ == '__main__':
    app.run(debug=True)                         # ззапускает сервер для разработки. Сервер ждёт запросов от браузера; остановить его можно сочетанием Ctrl+C в терминале.