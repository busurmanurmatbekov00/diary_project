from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Grade, Schedule, AcademicCalendar, Student, Teacher

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'first_name', 'last_name')

class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['student', 'subject', 'grade']

class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = ['student_class', 'subject', 'day', 'time', 'room']

class CalendarForm(forms.ModelForm):
    class Meta:
        model = AcademicCalendar
        fields = ['title', 'date', 'description', 'event_type', 'image']