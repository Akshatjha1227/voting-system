
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)      # Email unique
    department = models.CharField(max_length=100)
    scholer = models.CharField(max_length=50, unique=True)   # Enrollment unique
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.name



class Candidate(models.Model):
    DEPARTMENT_CHOICES = [
        ("Computer Science", "Computer Science"),
        ("Information Technology", "Information Technology"),
        ("Electronics", "Electronics"),
        ("Mechanical", "Mechanical"),
        ("Civil", "Civil"),
    ]
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100,choices=DEPARTMENT_CHOICES)

    # Correct FileField + Upload Path
    image = models.FileField(upload_to='candidates/')  

    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.name
    
class VoteRecord(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} voted for {self.candidate.name}"
