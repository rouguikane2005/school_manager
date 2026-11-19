from django.contrib import admin
from django.urls import path, include
from students.views import home, student_list, student_detail, students_by_class, teacher_list, liste_des_professeurs
from students.views import home, student_list, student_detail, about
urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name='home'),
    path('students/', student_list, name='student_list'),
    path('students/<int:id>/', student_detail, name='student_detail'),
    path('about/', about, name='about'),
    path('classe/<str:classe>/', students_by_class,
name='students_by_class'),
path('teacher/', teacher_list, name='teacher_list'),
path('teachers/', teacher_list, name='teachers_list'),
path('enseignant/', liste_des_professeurs, name='enseignant'),
path('enseignants/', liste_des_professeurs, name='enseignants'),
]
