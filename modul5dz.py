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
        data = self.__dict__

        filename = f"{self.__class__.__name__.lower()}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"Данные сохранены в файл: {filename}")

class Post(Model):
    def __init__(self, title="", content="", author=""):
        self.title = title
        self.content = content
        self.author = author


my_post = Post("Заголовок", "Текст поста", "Автор")
my_post.save()