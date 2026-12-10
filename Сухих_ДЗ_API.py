import requests
import plotly.express as px

# Языки из задания
languages = ['javascript', 'ruby', 'c', 'java', 'perl', 'haskell', 'go']

headers = {'Accept': 'application/vnd.github.v3+json'}

for language in languages:
    # Главное изменение: язык подставляется в запрос вместо python
    url = (
        "https://api.github.com/search/repositories"
        f"?q=language:{language}&sort=stars&order=desc"
    )
    r = requests.get(url, headers=headers)
    print(f"{language}: status code {r.status_code}")

    if r.status_code != 200:
        print(f"  Не удалось получить данные для {language}, пропускаю.")
        continue

    response_dict = r.json()
    repo_dicts = response_dict['items']

    # Собираем данные для диаграммы
    repo_links, stars, hover_texts = [], [], []
    for repo_dict in repo_dicts:
        repo_name = repo_dict['name']
        repo_url = repo_dict['html_url']
        repo_links.append(f"<a href='{repo_url}'>{repo_name}</a>")

        stars.append(repo_dict['stargazers_count'])

        owner = repo_dict['owner']['login']
        # У некоторых проектов описания нет (None), поэтому подстраховываемся.
        description = repo_dict['description'] or 'Нет описания'
        hover_texts.append(f"{owner}<br />{description}")

    # Строим диаграмму
    title = f"Most-Starred {language.capitalize()} Projects on GitHub"
    labels = {'x': 'Repository', 'y': 'Stars'}
    fig = px.bar(x=repo_links, y=stars, title=title, labels=labels,
                 hover_name=hover_texts)

    fig.update_layout(title_font_size=28, xaxis_title_font_size=20,
                      yaxis_title_font_size=20)
    fig.update_traces(marker_color='SteelBlue', marker_opacity=0.6)

    # Сохраняем каждую диаграмму в отдельный HTML-файл, чтобы не открывалось сразу семь вкладок браузера
    fig.write_html(f"{language}_repos.html")
    print(f"  Сохранено: {language}_repos.html")