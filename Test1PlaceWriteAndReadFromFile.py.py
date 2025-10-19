import requests


def make_call_and_save_field():
    # URL для вызова POST
    base_url = 'https://rahulshettyacademy.com'
    key = '?key=qaclick123'  # параметр для всех запросов
    post_resource = '/maps/api/place/add/json'  # ресурс метода POST
    url_post = base_url + post_resource + key

    # Данные для отправки в формате JSON
    json_for_creating_location = {
        "location": {
            "lat": -38.383494,
            "lng": 33.427362
        }, "accuracy": 50,
        "name": "Frontline house",
        "phone_number": "(+91) 983 893 3937",
        "address": "29, side layout, cohen 09",
        "types": [
            "shoe park",
            "shop"
        ],
        "website": "http://google.com",
        "language": "French-IN"
    }
    # Выполнение запроса
    response_post = requests.post(url_post, json=json_for_creating_location)

    # Проверка статуса ответа
    if response_post.status_code == 200:
        # Получение результата в формате JSON
        result_post = response_post.json()
        place_id = result_post.get('place_id')

        # Добавление значения place_id в файл
        with open('results_file.txt', "a") as file:
            file.write(place_id + "\n")  # Записываем значение поля и перенос строки
        print(f"place_id = '{place_id}', сохранено в файл results_file.txt")
    else:
        print(f"Ошибка при вызове: статус код = {response_post.status_code}")


# Выполнение 5 вызовов POST
for i in range(1, 6):
    make_call_and_save_field()


def read_and_make_requests(file_path):
    """Вычитываем данные из файла и делаем GET запрос"""
    base_url = 'https://rahulshettyacademy.com'
    get_resource = '/maps/api/place/get/json'  # ресурс метода GET
    key = '?key=qaclick123'  # key для всех запросов

    # Открытие файла для чтения
    with open(file_path, "r") as file:
        # Чтение всех строк файла
        place_ids = file.readlines()

        # Удаление символов новой строки из каждого place_id
        place_ids = [place_id.strip() for place_id in place_ids]
        for place_id in place_ids:
            # Формирование URL с place_id
            get_url = base_url + get_resource + key + "&place_id=" + place_id
            print(get_url)
            # Выполнение запроса
            get_response = requests.get(get_url)

            # Проверка статуса ответа
            if get_response.status_code == 200:
                # Вывод результата
                print(f"Запрос для place_id {place_id} успешно выполнен. Результат:")
                print(get_response.json())
            else:
                print(f"Ошибка при запросе для place_id {place_id}: {get_response.status_code}")


# Путь к файлу с place_id
file_path = "D:\PapkaPrograms\TestGoogleMaps\pythonProject/results_file.txt"
# Вызов функции для чтения и выполнения запросов
read_and_make_requests(file_path)