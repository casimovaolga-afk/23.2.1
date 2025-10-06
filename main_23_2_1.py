from filmru_parser import FilmRuParser
from exporter_23_2_1 import save_to_json

def main():
    parser = FilmRuParser()
    films = parser.get_films_online()  # Метод для парсинга фильмов с /online/movies
    save_to_json(films, 'films_online.json')
    print(f"Собрано {len(films)} фильмов онлайн. Результат сохранён в films_online.json")

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print("Произошла ошибка:", e)
