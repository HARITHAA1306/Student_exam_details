from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'name',
            'roll_number',
            'department',
            'course',
            'practical_mark',
            'online_exam_mark',
            'staff_name',
        ]
