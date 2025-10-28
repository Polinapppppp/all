class StringVar:
    def __init__(self, initial_value=""):
        self.value=str(initial_value)
    def set(self, new_value):
        self.value=str(new_value)
    def get(self):
        return self.value


if __name__=="__main__":
    my_string=StringVar("Привет")
    print({my_string.get()})
    my_string.set("Hello")
    print({my_string.get()})


class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def move(self, dx=0, dy=0):
        self.x += dx
        self.y += dy


if __name__ == "__main__":
    point_a = Point(3, 4)
    point_b = Point(1, 2)

    print(f"Точка A: {point_a}")
    print(f"Точка B: {point_b}")



import json


class Model:
    def save(self):
        data = {}
        for attr_name in dir(self):
            if not attr_name.startswith('_'):
                attr_value = getattr(self, attr_name)
                if not callable(attr_value):
                    data[attr_name] = attr_value

        if not hasattr(Model, 'file_counter'):
            Model.file_counter = 0
        Model.file_counter += 1

        filename = f"{self.__class__.__name__.lower()}_{Model.file_counter}.json"

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"Данные сохранены в файл: {filename}")
        return filename


class Post(Model):
    def __init__(self, title="", content="", author=""):
        self.title = title
        self.content = content
        self.author = author


if __name__ == "__main__":
    # Создаем несколько постов
    post1 = Post("Первый пост", "Содержание первого поста", "Автор1")
    post2 = Post("Второй пост", "Содержание второго поста", "Автор2")
    post3 = Post("Третий пост", "Содержание третьего поста", "Автор3")

    # Сохраняем все объекты - каждый в свой файл!
    post1.save()  # post_1.json
    post2.save()  # post_2.json
    post3.save()  # post_3.json