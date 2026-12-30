from django.urls import path
from . import views

urlpatterns = [
    # LOGIN & SIGNUP
    path('login/', views.user_login, name='login'),
    path('signup/', views.user_signup, name='signup'),
    path('logout/', views.user_logout, name='logout'),

    # DASHBOARD
    path('', views.dashboard, name='dashboard'),

    # STUDENT MANAGEMENT
    path('add/', views.add_student, name='add_student'),
    path('students/', views.student_list, name='student_list'),
    path('view/<int:id>/', views.student_detail, name='student_detail'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),

    # ADMIN DASHBOARD
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]