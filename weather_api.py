import requests
import json

city = input("Введи місто: ").strip()
if city == "":
    print("Не можна вводити пусте поле!")
    exit()

url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url, timeout=10)
    
    response.raise_for_status()
    
    data = response.json()
    
    
    valid = True
    if "weather" in data and len(data["weather"]) >= 3:
        for day in data["weather"][:3]:
            
            if "date" not in day:
                print("Відсутній ключ date")
                valid = False
            if "maxtempC" not in day:
                print("Відсутній ключ maxtempC")
                valid = False
            if "mintempC" not in day:
                print("Відсутній ключ mintempC")  
                valid = False
                
            try:
                max_temp = int(day["maxtempC"])
                min_temp = int(day["mintempC"])
            
            except ValueError:
                print("Температура має неправильний формат!")
                exit()
                
            if not valid:
                print("Виявлено неповні дані!")
                exit()
    
    
        max_today = data["weather"][0]["maxtempC"]
        min_today = data["weather"][0]["mintempC"]
        max_tomorrow = data["weather"][1]["maxtempC"]
        min_tomorrow = data["weather"][1]["mintempC"]
        max_after_tomorrow = data["weather"][2]["maxtempC"]
        min_after_tomorrow = data["weather"][2]["mintempC"]
        try:
            wermest_day =  max(data["weather"][:3], key=lambda x: int(x["maxtempC"]))
        
        except ValueError:
            print("Виникла помилка при перетворення температури!")
            exit()
        result = [
            {
            "Сьогодні": f"Найтепліша температура: {max_today}, Найхолодніша: {min_today}"
            },
            {
            "Завтра": f"Найтепліша температура: {max_tomorrow}, Найхолодніша: {min_tomorrow}"
            },
            {
            "Після завтра": f"Найтепліша температура: {max_after_tomorrow}, Найхолодніша: {min_after_tomorrow}"
            },
            {
            "Найтепліший день": {
                "Дата": wermest_day["date"],
                "Максимальна температура": wermest_day["maxtempC"]
            }
            }
        ]
        
        
        with open("forecast.json", "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)
                
        with open("forecast.json", "r", encoding="utf-8") as file:
            res = json.load(file)
                
            res = json.dumps(res, indent=4, ensure_ascii=False)
                
            print(res)
    else:
        print("Помилка пошуку")
        
except requests.exceptions.RequestException as e:
    print(f"Сталася помилка! {e}")