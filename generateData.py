import csv
import random

# Твої 10 об'єктів
objects = [
    {"id": 1, "name": "Станція №3018 (Жилянська)", "type": "air", "base_val": 15.0, "limit": 15.0},
    {"id": 2, "name": "Пост №5 (Рейтарська)", "type": "radiation", "base_val": 0.12, "limit": 0.3},
    {"id": 3, "name": "Бювет (Липинського)", "type": "water", "base_val": 0.15, "limit": 0.2},
    {"id": 4, "name": "Станція №14 (Йорданська)", "type": "air", "base_val": 14.0, "limit": 15.0},
    {"id": 5, "name": "Бювет (Бендукідзе)", "type": "water", "base_val": 0.1, "limit": 0.2},
    {"id": 6, "name": "ТЕЦ-5", "type": "energy", "base_val": 3000, "limit": 3000},
    {"id": 7, "name": "Завод Оболонь", "type": "energy", "base_val": 2500, "limit": 3000},
    {"id": 8, "name": "Київводоканал", "type": "water", "base_val": 0.08, "limit": 0.2},
    {"id": 9, "name": "Станція №20 (пр. Перемоги)", "type": "air", "base_val": 18.0, "limit": 15.0},
    {"id": 10, "name": "Голосіївський ліс", "type": "soil", "base_val": 4.0, "limit": 5.0}
]

months = ["2023-01", "2023-02", "2023-03", "2023-04", "2023-05", "2023-06", 
          "2023-07", "2023-08", "2023-09", "2023-10", "2023-11", "2023-12"]

with open('monitoring_data.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["Month", "ID", "Name", "Type", "Value", "Norm_GDK"])
    
    for obj in objects:
        for month in months:
            # Створюємо коливання (взимку ТЕЦ споживає більше, влітку менше і т.д.)
            if obj["type"] == "energy" and month in ["2023-01", "2023-02", "2023-12"]:
                val = obj["base_val"] * random.uniform(1.2, 1.5) # Зимовий пік
            elif obj["type"] == "energy" and month in ["2023-06", "2023-07", "2023-08"]:
                val = obj["base_val"] * random.uniform(0.5, 0.8) # Літній спад
            else:
                val = obj["base_val"] * random.uniform(0.8, 1.2) # Звичайні коливання
                
            writer.writerow([month, obj["id"], obj["name"], obj["type"], round(val, 3), obj["limit"]])

print("Файл monitoring_data.csv успішно згенеровано! (120 записів)")