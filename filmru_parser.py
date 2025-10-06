import requests
from bs4 import BeautifulSoup

class FilmRuParser:
    BASE_URL = 'https://www.film.ru'

    def get_films_online(self):
        url = self.BASE_URL + '/online/serials'
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        films = []

        # Ищем все карточки сериалов
        cards = soup.select('div.b-card__container')
        for card in cards:
            title_tag = card.select_one('a.b-card__title')
            title = title_tag.text.strip() if title_tag else None
            link = self.BASE_URL + title_tag['href'] if title_tag and title_tag.has_attr('href') else None

            genre_tag = card.select_one('span.b-card__genre')
            genre = genre_tag.text.strip() if genre_tag else ''

            films.append({
                'title': title,
                'link': link,
                'genre': genre
            })

        return films
