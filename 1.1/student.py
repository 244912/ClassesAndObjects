
class Student:
    def __init__(self):
        self.name = ""      
        self.age = 0        
        self.grade = ""     


def main():
    
    student1 = Student()
    student2 = Student()
    student3 = Student()

    student1.name = "Dominic"
    student1.age = 19
    student1.grade = "1"

    student2.name = "Olivia"
    student2.age = 21
    student2.grade = "3"

    student3.name = "Kuba"
    student3.age = 20
    student3.grade = "2"

    print('LISTA STUDENTÓW')
    print('================')
    print(f'{student1.name}, {student1.age} lat, rok {student1.grade}')
    print(f'{student2.name}, {student2.age} lat, rok {student2.grade}')
    print(f'{student3.name}, {student3.age} lat, rok {student3.grade}')

if __name__ == "__main__":
    main()