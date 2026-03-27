from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Ученик'),
        ('teacher', 'Учитель'),
        ('admin', 'Администратор'),
        ('director', 'Директор'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    phone = models.CharField(max_length=20, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

class Class(models.Model):
    name = models.CharField(max_length=50, unique=True)
    class_teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, limit_choices_to={'role': 'teacher'})
    
    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=100)
    teachers = models.ManyToManyField(User, limit_choices_to={'role': 'teacher'})
    
    def __str__(self):
        return self.name

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_class = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.student_class}"

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    subjects = models.ManyToManyField(Subject)
    
    def __str__(self):
        return self.user.get_full_name()

class Schedule(models.Model):
    DAY_CHOICES = (
        ('monday', 'Понедельник'),
        ('tuesday', 'Вторник'),
        ('wednesday', 'Среда'),
        ('thursday', 'Четверг'),
        ('friday', 'Пятница'),
        ('saturday', 'Суббота'),
    )
    student_class = models.ForeignKey(Class, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    day = models.CharField(max_length=20, choices=DAY_CHOICES)
    time = models.TimeField()
    room = models.CharField(max_length=20)
    
    class Meta:
        ordering = ['day', 'time']
    
    def __str__(self):
        return f"{self.student_class} - {self.subject} - {self.get_day_display()} {self.time}"

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.IntegerField()
    date = models.DateField(auto_now_add=True)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'teacher'})
    
    def __str__(self):
        return f"{self.student} - {self.subject}: {self.grade}"

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.BooleanField(default=True)  # True - присутствовал, False - отсутствовал
    reason = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.student} - {self.date}: {'Присутствовал' if self.status else 'Отсутствовал'}"

class AcademicCalendar(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()
    description = models.TextField()
    event_type = models.CharField(max_length=50)  # праздник, каникулы, экзамен и т.д.
    image = models.ImageField(upload_to='calendar/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.title} - {self.date}"