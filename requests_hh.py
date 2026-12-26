import requests
import os
import base64
import json

def search_github(keyword, language):
    token = os.getenv('GITHUB_TOKEN')                               # задаем мой токен для запроса на github
    headers = {'Authorization': f'Bearer {token}',                  # форма отправки токена
               'Accept': 'application/vnd.github.text-match+json',  # задаем ответ в json
               'X-GitHub-Api-Version': '2022-11-28',                # версия api
               }
    search_query = f'{keyword} language:{language}'
    response = requests.get('https://api.github.com/search/code',
                            params={'q': search_query, 'per_page': 5},
                            headers=headers,
                            timeout=15)
    print(response.status_code)
    print(response.text[:500])

    def found_danger_eval(encoding_file):
        lines_with_eval = []
        for line in encoding_file.splitlines():
            line = line.strip()

            if ('eval(' in line
                and not line.startswith('def eval(')
                and '.eval(' not in line
                and line != 'eval()'):

                lines_with_eval.append(line)
        if lines_with_eval:
            print(lines_with_eval)
        else:
            print('eval Не найден')
        return lines_with_eval

    result = []
    data = response.json()
    for item in data['items']:
        print('\nПроверяю:', item['html_url'])
        file_response = requests.get(item['url'], headers=headers)

        if file_response.status_code != 200:
            print(f'Ошибка не удалось загрузить файл {file_response.status_code}')
            continue


        file_data = file_response.json()
        encoding_file = base64.b64decode(file_data['content']).decode('utf-8')
        found_eval = found_danger_eval(encoding_file)

        if found_eval:                                                                  # если есть потанциальные опасныве команды
            result.append({'repository_url': item['repository']['html_url'],            # ссылка на репозиторий
                           'keywords': ['eval', 'python'],                              # ключевое слово по которому вели поиск
                           'module_name': item['path'],                                 # название или путь к файлу
                           'module_url': item['html_url'],                              # ссылка на файл
                           'unsafe_code_type': 'eval',                                  # тип совпадения который нашли
                           'status': 'Потенциально опасен',                             # статус
                           'matched_lines': found_eval})                                # список опасных строк котрый нашли
    print(result)

    with open('result.json', 'w', encoding='utf-8') as f:                               # записываем список потенциальных опасных в json
        json.dump(result, f, ensure_ascii=False, indent=4)
    return result

if __name__ == '__main__':
    search_github('eval', 'python')