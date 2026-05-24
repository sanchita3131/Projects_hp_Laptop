class customer:
    def __init__(self,name,mobileno,country):
        self.name=name
        self.mobileno=mobileno
        self.country=country
    def rescident(self):
        print(f"{self.name} is from {self.country}")
c1=customer('Ajay',1234567890,'Malasia') 
c2=customer('Sophie',5787493484,'America')
c2.rescident()
