class Teacher:
    school = "45-maktab"

    def __init__(self, fullname, subject):
        self.fullname = fullname
        self.subject = subject

    def show_info(self):
        print(f"Ism: {self.fullname}")
        print(f"Fan: {self.subject}")


t1 = Teacher("Ali Valiyev", "Matematika")
t2 = Teacher("Sardor Aliyev", "Ingliz tili")

t1.show_info()
print("----------")
t2.show_info()
