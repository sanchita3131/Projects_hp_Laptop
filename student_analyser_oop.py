class Student:
    school_name="Nath Valley"

    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        
        if not isinstance(marks, list):
            raise TypeError("Marks must be a list")

        for mark in marks:
            if not isinstance(mark, (int, float)):
                raise TypeError("Each mark must be a number")
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")
            
        self.marks = marks

    def add_mark(self,mark):
        self.marks.append(mark)

    def average(self):
        return sum(self.marks)/len(self.marks)
    
    def grade(self):
        avg=self.average()
        s_grade="Z"
        if (avg>=90):
            s_grade="A"
        elif(avg>=75 and avg<=89):
             s_grade="B"
        elif(avg>=50 and avg<=74):
             s_grade="C"
        else:
             s_grade="Failed"

        return s_grade
    
    @staticmethod
    def is_pass(mark):
        if mark>=50:
            return True
        else:
            return False
        
    def display(self):
        print("Name of the Student:",self.name,"\n")
        print("Roll number:",self.roll_no,"\n")
        print("Marks obtained by the student:",self.marks,"\n")
        print("Average Marks:",self.average(),"\n")
        print("Grade obtained by the student",self.grade(),"\n")


s1=Student("Raghav",20,[80,85,75,90,75])
s2=Student("Suman",20,[70,80,90,95,85])

s1.display()