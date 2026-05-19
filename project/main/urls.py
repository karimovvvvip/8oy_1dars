from django.urls import path
from . import views
from .views import course_students, student_detail, create_student, create_course


urlpatterns = [
    path('', views.index, name='index'),
    path('course/<int:course_id>/', course_students, name='course_students'),
    path('student/<int:student_id>/', student_detail, name='student_detail'),
    path('create-course/', create_course, name='create_course'),
    path('create-student/', create_student, name='create_student'),
    path('student/update/<int:student_id>/', views.update_student, name='update_student'),
]