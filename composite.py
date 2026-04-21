from abc import ABC, abstractmethod

# Абстрактілі компонент
class FileSystemComponent(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def display(self, indent=""):
        pass

    @abstractmethod
    def get_size(self):
        pass

# Файл класы (Leaf)
class File(FileSystemComponent):
    def __init__(self, name, size):
        super().__init__(name)
        self.size = size

    def display(self, indent=""):
        print(f"{indent}📄 Файл: {self.name} (Көлемі: {self.size} KB)")

    def get_size(self):
        return self.size

# Папка класы (Composite)
class Directory(FileSystemComponent):
    def __init__(self, name):
        super().__init__(name)
        self.children = []

    def add(self, component):
        if component not in self.children:
            self.children.append(component)
        else:
            print(f"Қате: {component.name} қазірдің өзінде бар.")

    def remove(self, component):
        if component in self.children:
            self.children.remove(component)
        else:
            print(f"Қате: {component.name} табылмады.")

    def display(self, indent=""):
        print(f"{indent}📂 Папка: {self.name}")
        for child in self.children:
            child.display(indent + "    ")

    def get_size(self):
        total_size = sum(child.get_size() for child in self.children)
        return total_size

# Клиенттік код
if __name__ == "__main__":
    # Құрылым жасау
    root = Directory("Root")
    docs = Directory("Documents")
    pics = Directory("Pictures")

    file1 = File("resume.pdf", 120)
    file2 = File("script.py", 45)
    photo1 = File("vacation.jpg", 2500)

    # Иерархияны жинау
    root.add(docs)
    root.add(pics)
    docs.add(file1)
    docs.add(file2)
    pics.add(photo1)

    # Мәліметті шығару
    root.display()
    print(f"\nЖалпы жүйе көлемі: {root.get_size()} KB")