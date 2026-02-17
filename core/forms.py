from django import forms
from .models import Student, Achievement

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'



class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        exclude = ['student']   # IMPORTANT CHANGE


