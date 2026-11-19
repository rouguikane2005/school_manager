from django.db import models
class Student(models.Model):
    ine=models.CharField(max_length=10)
    prenom=models.CharField(max_length=20)
    nom=models.CharField(max_length=10)
    email=models.EmailField(max_length=50)
    date_naissance=models.DateField()
    createdat=models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.prenom

class Inscription(models.Model):
    date_inscription=models.DateField(auto_now_add=True)
    montant_inscription=models.FloatField()
    Student=models.ForeignKey(Student, on_delete=models.CASCADE)


     

# Create your models here.
