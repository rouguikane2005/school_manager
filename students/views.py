from django.http import Http404
from django.shortcuts import render
from .models import Student
# Données temporaires : elles viendront de la base de données plus tard
TEACHERS = [
{"first_name": "Mamadou", "last_name": "Ba", "subject": "Mathématiques"},
{"first_name": "Aïssatou", "last_name": "Sy", "subject": "Informatique"},
{"first_name": "Cheikh", "last_name": "Diallo", "subject": "Anglais"},
]
def home(request):
    nb_etudiants= Student.objects.count()
    context = {
       "school_name": "Lycée d'Excellence de Dakar",
    "nb_etudiants": nb_etudiants,
} 
    return render(request, "students/home.html", context)

def student_list(request):
   students= Student.objects.all()
   context = {"students": students}
   return render(request, "students/student_list.html", context)


def student_detail(request, id):
    student = next((s for s in STUDENTS if s["id"] == int(id)), None)
    if student is None:
       raise Http404("Étudiant introuvable")
    context = {"student": student}
    return render(request, "students/student_detail.html", context)

def about(request):
  return render(request, "students/about.html")

def students_by_class(request, classe):
  filtered = [s for s in STUDENTS if s['classe'] == classe]
  for student in STUDENTS:
    if student["classe"] == classe:
     context = {"students": filtered,"classe": classe}
  return render(request, "students/student_list.html", context)


def teacher_list(request):
  context = {"teachers": TEACHERS}
  return render(request, "students/teachers.html",context)

def liste_des_professeurs(request):
    return render(request, "students/enseignants.html")