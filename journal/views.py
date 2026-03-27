from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

# ============ ОСНОВНЫЕ VIEWS ============
from django.shortcuts import redirect

def home(request):
    """Перенаправляет на логин или на дашборд если пользователь уже вошел"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    else:
        return redirect('login')
    
@login_required
def dashboard(request):
    """Главная страница после входа"""
    user = request.user
    
    # Простой вывод по ролям
    if user.role == 'student':
        return render(request, 'journal/student_dashboard.html', {
            'user': user
        })
    elif user.role == 'teacher':
        return render(request, 'journal/teacher_dashboard.html', {
            'user': user
        })
    elif user.role == 'admin':
        return render(request, 'journal/admin_dashboard.html', {
            'user': user
        })
    elif user.role == 'director':
        return render(request, 'journal/director_dashboard.html', {
            'user': user
        })
    else:
        return HttpResponse(f"Привет, {user.username}! Роль не определена.")

def home(request):
    """Главная страница для гостей"""
    return render(request, 'journal/home.html')

# ============ УЧЕНИК ============

class StudentScheduleView(LoginRequiredMixin, ListView):
    template_name = 'journal/student_schedule.html'
    
    def get_queryset(self):
        # Заглушка - вернем пустой список
        return []
    
    def dispatch(self, request, *args, **kwargs):
        # Проверяем роль
        if not request.user.is_authenticated or request.user.role != 'student':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

class StudentGradesView(LoginRequiredMixin, ListView):
    template_name = 'journal/student_grades.html'
    
    def get_queryset(self):
        return []
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'student':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

# ============ УЧИТЕЛЬ ============

class TeacherAddGradeView(LoginRequiredMixin, CreateView):
    template_name = 'journal/add_grade.html'
    success_url = reverse_lazy('dashboard')
    
    def get_form(self, form_class=None):
        from django import forms
        class SimpleGradeForm(forms.Form):
            student = forms.CharField(label='Ученик')
            subject = forms.CharField(label='Предмет')
            grade = forms.IntegerField(label='Оценка', min_value=1, max_value=5)
        return SimpleGradeForm(**self.get_form_kwargs())
    
    def form_valid(self, form):
        # Просто редирект, без сохранения
        return redirect(self.success_url)
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'teacher':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

class TeacherStudentsView(LoginRequiredMixin, ListView):
    template_name = 'journal/teacher_students.html'
    
    def get_queryset(self):
        return []
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'teacher':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

# ============ АДМИНИСТРАТОР ============

class AdminCreateUserView(LoginRequiredMixin, CreateView):
    template_name = 'journal/admin_create_user.html'
    success_url = reverse_lazy('dashboard')
    
    def get_form(self, form_class=None):
        from django import forms
        from django.contrib.auth.forms import UserCreationForm
        return UserCreationForm(**self.get_form_kwargs())
    
    def form_valid(self, form):
        # Просто редирект
        return redirect(self.success_url)
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'admin':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

class AdminScheduleView(LoginRequiredMixin, CreateView):
    template_name = 'journal/admin_schedule.html'
    success_url = reverse_lazy('dashboard')
    
    def get_form(self, form_class=None):
        from django import forms
        class SimpleScheduleForm(forms.Form):
            class_name = forms.CharField(label='Класс')
            subject = forms.CharField(label='Предмет')
            day = forms.CharField(label='День недели')
            time = forms.TimeField(label='Время')
        return SimpleScheduleForm(**self.get_form_kwargs())
    
    def form_valid(self, form):
        return redirect(self.success_url)
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'admin':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

class AdminCalendarView(LoginRequiredMixin, CreateView):
    template_name = 'journal/admin_calendar.html'
    success_url = reverse_lazy('dashboard')
    
    def get_form(self, form_class=None):
        from django import forms
        class SimpleCalendarForm(forms.Form):
            title = forms.CharField(label='Название события')
            date = forms.DateField(label='Дата')
            description = forms.CharField(widget=forms.Textarea, label='Описание')
        return SimpleCalendarForm(**self.get_form_kwargs())
    
    def form_valid(self, form):
        return redirect(self.success_url)
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'admin':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

# ============ ДИРЕКТОР ============

class DirectorReportsView(LoginRequiredMixin, ListView):
    template_name = 'journal/director_reports.html'
    
    def get_queryset(self):
        return []
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Примерные данные
        context['total_students'] = 0
        context['total_teachers'] = 0
        context['average_grade'] = 0
        return context
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'director':
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

# ============ ОБЩИЕ ============

class CalendarView(ListView):
    template_name = 'journal/calendar.html'
    
    def get_queryset(self):
        return []