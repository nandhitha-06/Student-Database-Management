from django.db import models

class Student(models.Model):

    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    gender = models.CharField(max_length=10)
    department = models.CharField(max_length=50)
    year = models.IntegerField()
    dob = models.DateField()
    address = models.TextField()

    def __str__(self):
        return self.name