class Employee:
    def __init__(self,name,age, position):
        self.name = name
        self.age = age
        self.position = position
    def get_infor(self):
        return f"{self.name} = {self.age} = {self.position}"
    @staticmethod
    def is_valid_position(position):
        valid_position = ["MANAGER", "COOK", "JANITOR", "CASHER"]
        return position in valid_position
employee1 = Employee("CardiKhang", 20, 'MANAGER')
employee2 = Employee("HuuKhang", 21, "COOK")
employee3 = Employee("NguyenKhang", 22, "JANOTOR")
print(employee1.get_infor())
print(employee2.get_infor())
print(employee3.get_infor())
print(Employee.is_valid_position("CASHER"))
