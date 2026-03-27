from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView  # ← ДОБАВЬ ЭТУ СТРОКУ

urlpatterns = [
    path('', RedirectView.as_view(url='/login/', permanent=False)),  # Теперь работает
    path('admin/', admin.site.urls),
    path('', include('journal.urls')),
]