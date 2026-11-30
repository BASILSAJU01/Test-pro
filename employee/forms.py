from django.contrib.admin import widgets
from django import forms
from .models import Department, Employee


class EmployeeForm(forms.ModelForm):
    
    class Meta:
        model = Employee
        fields = ['name','email','phone', 'designation', 'department', 'joining_date', 'salary', 'position', 'is_active']

        widgets = {
            'joining_date': forms.DateInput(attrs={'type':'date'})
        }


class DepartmentForm(forms.ModelForm):

    class Meta: 
        model=Department
        fields = ['name','desc'] 