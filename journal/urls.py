from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Главная страница теперь перенаправляет
    path('login/', auth_views.LoginView.as_view(template_name='journal/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.dashboard, name='dashboard'),
    
    # Ученик
    path('student/schedule/', views.StudentScheduleView.as_view(), name='student_schedule'),
    path('student/grades/', views.StudentGradesView.as_view(), name='student_grades'),
    
    # Учитель
    path('teacher/add-grade/', views.TeacherAddGradeView.as_view(), name='add_grade'),
    path('teacher/students/', views.TeacherStudentsView.as_view(), name='teacher_students'),
    
    # Администратор
    path('admin/create-user/', views.AdminCreateUserView.as_view(), name='admin_create_user'),
    path('admin/schedule/', views.AdminScheduleView.as_view(), name='admin_schedule'),
    path('admin/calendar/', views.AdminCalendarView.as_view(), name='admin_calendar'),
    
    # Директор
    path('director/reports/', views.DirectorReportsView.as_view(), name='director_reports'),
    
    # Общие
    path('calendar/', views.CalendarView.as_view(), name='calendar'),
]