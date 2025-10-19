import requests

class Test_New_Location():
    """Работа с новой локацией"""


    def test_create_new_location(self):
        """Создание новой локации"""

        base_url = 'https://rahulshettyacademy.com' # базовый URL
        key = '?key=qaclick123' # базовый параметр для всех запросов
        post_resource_url = '/maps/api/place/add/json'# приставка для всех POST запросов

        """Создание новой локации через POST"""
        url_for_post = base_url +  post_resource_url +key
        print(url_for_post)

        json_for_create_new_location =\
        {
        "location": {
        "lat": -44.383494,
        "lng": 44.427362
        },
        "accuracy": 50,
        "name": "Frontline house",
        "phone_number": "(+91)777 893 3937",
        "address": "29, side layout, cohen 09",
        "types": [
        "shoe park",
        "shop"
        ],
        "website": "http://google.com",
        "language": "French-IN"
        }

        result_post = requests.post(url_for_post, json=json_for_create_new_location)
        print(result_post.text)

        print("Status code =" + str(result_post.status_code))
        assert 200 == result_post.status_code
        if result_post.status_code == 200:
            print('Статус код 200. Создана новая локация')
        else:
            print('Статус код не 200. Не создана новая локация')

        check_post = result_post.json()
        check_info_post = check_post.get("status")
        print('Поле статус имеет значение - ' + check_info_post)
        assert check_info_post == 'OK'
        print('Статус ответа совпадает с эталоном')
        place_id = check_post.get("place_id")
        print('Поле place_id имеет значение - ' + place_id)


        """Проверка созданной новой локации"""
        get_resource_url = '/maps/api/place/get/json'  # приставка для всех GET запросов
        get_url = base_url + get_resource_url + key + '&place_id=' + place_id
        print(get_url)
        result_get = requests.get(get_url)
        print(result_get.text)
        print("Status code =" + str(result_get.status_code))
        assert 200 == result_get.status_code
        if result_get.status_code == 200:
            print('Статус код GET = 200. Проверка создания локации пройдена')
        else:
            print('Статус код GET != 200. Проверка создания локации не пройдена')



        """Изменение новой локации через PUT"""
        put_resource_url = '/maps/api/place/update/json'  # приставка для всех PUT запросов
        put_url = base_url + put_resource_url + key
        print(put_url)
        json_for_update_location =\
        {
            "place_id": place_id,
            "address": "777 Lenina street, RU",
            "key": "qaclick123"
        }

        result_put = requests.put(put_url, json=json_for_update_location)
        print(result_put.text)

        print("Status code =" + str(result_put.status_code))
        assert 200 == result_put.status_code
        if result_put.status_code == 200:
            print('Статус код 200. Обновлена новая локация')
        else:
            print('Статус код не 200. Не обновлена новая локация')

        check_put = result_put.json()
        check_message_put = check_put.get('msg')
        print(check_message_put)
        assert check_message_put == "Address successfully updated"
        print('Сообщение об обновлении совпадает с эталоном')


        """Проврека изменение новой локации через GET"""
        get_resource_url = '/maps/api/place/get/json'  # приставка для всех GET запросов
        get_url = base_url + get_resource_url + key + '&place_id=' + place_id
        print(get_url)
        result_get = requests.get(get_url)
        print(result_get.text)
        print("Status code =" + str(result_get.status_code))
        assert 200 == result_get.status_code
        if result_get.status_code == 200:
            print('Статус код GET = 200. Проверка изменения локации пройдена')
        else:
            print('Статус код GET != 200. Проверка изменения локации не пройдена')

        check_address = result_get.json()
        check_address_info = check_address.get('address')
        print(check_address_info)
        assert check_address_info == "777 Lenina street, RU"
        print('Сообщение об адресе совпадает с эталоном')


        """Удаление новой локации через DELETE"""
        delete_resource_url = '/maps/api/place/delete/json'  # приставка для всех DELETE запросов
        delete_url = base_url + delete_resource_url + key
        print(delete_url)
        json_for_delete_location = \
            {
                "place_id": place_id
            }
        result_delete = requests.delete(delete_url, json=json_for_delete_location)
        print(result_delete.text)

        print("Status code =" + str(result_delete.status_code))
        assert 200 == result_delete.status_code
        if result_delete.status_code == 200:
            print('Статус код GET = 200. Удалении локации пройдено')
        else:
            print('Статус код GET != 200. Удалении локации не пройдено')

        check_after_delete = result_delete.json()
        check_message_delete = check_after_delete.get('status')
        print(check_message_delete)
        assert check_message_delete == "OK"



        """Проврека удаления новой локации через GET"""
        get_resource_url = '/maps/api/place/get/json'  # приставка для всех GET запросов
        get_url = base_url + get_resource_url + key + '&place_id=' + place_id
        print(get_url)
        result_get = requests.get(get_url)
        print(result_get.text)
        print("Status code =" + str(result_get.status_code))
        assert 404 == result_get.status_code
        if result_get.status_code == 404:
            print('Статус код GET = 404.')
        else:
            print('Статус код GET != 404.')

        check_get_after_delete = result_get.json()
        check_message__get_after_delete = check_get_after_delete.get('msg')
        print(check_message__get_after_delete)
        assert check_message__get_after_delete == "Get operation failed, looks like place_id  doesn't exists"
        print('Сообщение об удалении совпадает с эталоном')






new_place = Test_New_Location()
new_place.test_create_new_location()
