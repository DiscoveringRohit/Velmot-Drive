"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from myapp import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path('compare/', views.compare, name="compare"),
    path('more/', views.more, name="more"),
    path('usedCar/', views.usedCar, name="usedCar"),
    path('news/', views.news, name="news"),
    path('contact/', views.contact, name="contact"),
    path('about/', views.about, name="about"),
    path('login/', views.login, name="login"),
    path('register/', views.register, name="register"),
    path('logout/', views.logout, name="logout"),
    path('employee/dashboard/', views.employee_dashboard, name="employee_dashboard"),
    path('employee/car/add/', views.add_car, name="add_car"),
    path('employee/car/edit/<int:car_id>/', views.edit_car, name="edit_car"),
    path('employee/car/delete/<int:car_id>/', views.delete_car, name="delete_car"),
    path('admin-dashboard/', views.admin_dashboard, name="admin_dashboard"),
    path('message/status/<int:message_id>/', views.update_message_status, name="update_message_status"),
    path('message/delete/<int:message_id>/', views.delete_message, name="delete_message"),
    path('admin-dashboard/toggle-staff/<int:user_id>/', views.toggle_staff_status, name="toggle_staff_status"),
    path('admin-dashboard/create-employee/', views.create_employee, name="create_employee"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



