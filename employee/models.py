from django.db import models

# Create your models here.

class Department(models.Model):
    name = models.CharField(max_length=100,unique=True)
    desc = models.CharField(max_length=150,null=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    designation = models.CharField(max_length=100)

    salary = models.DecimalField(max_digits=10, decimal_places=2)

    joining_date = models.DateField()

    department = models.ForeignKey(Department, on_delete=models.CASCADE,related_name='employees')

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):

        return self.name
        