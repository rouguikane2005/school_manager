from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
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

STUDENTS = [
    {
      "id": 1,
      "first_name": "Awa",
     "last_name": "Diop", 
     "email": "awa.diop@ecole.sn",
     "classe": "L1", 
     "active": True
     },
    {
      "id": 2,
     "first_name": "Moussa", 
     "last_name": "Fall", 
     "email": "moussa.fall@ecole.sn",
         "classe": "L2", 
         "active": True
         },
    {
      "id": 3, 
     "first_name": "Fatou",
     "last_name": "Ndiaye",
     "email": "fatou.ndiaye@ecole.sn",
             "classe": "L1", 
             "active": False
             },
]

@login_required
def student_list(request):
    query = request.GET.get("q", "")
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    context = {
        "students": students,
        "query": query
    }

    return render(request, "students/student_list.html", context)

@login_required
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    context = {"student": student}
    return render(request, "students/student_detail.html", context)
def about(request):
  return render(request, "students/about.html")

@login_required
def students_by_class(request, classe):
    students = Student.objects.filter(classe=classe)

    context = {
        "students": students,
        "classe": classe
    }

    return render(request, "students/student_list.html", context)

def teacher_list(request):
  context = {"teachers": TEACHERS}
  return render(request, "students/teachers.html",context)

def liste_des_professeurs(request):
    return render(request, "students/enseignants.html")

@login_required
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            student = form.save()
            messages.success(request, f"{student} a été inscrit(e).")
            return redirect("students:detail", id=student.id)

    else:
        form = StudentForm()

    context = {
        "form": form,
        "title": "Inscrire un étudiant"
    }

   
    return render(request, "students/student_form.html", context)

@login_required
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(
                request, f"La fiche de {student} a été mise à jour."
            )
            return redirect("students:detail", id=student.id)

    else:
        form = StudentForm(instance=student)

    context = {
        "form": form,
        "title": f"Modifier {student}",
        "student": student
    }

    return render(request, "students/student_form.html", context)

@login_required
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        name = str(student)
        student.delete()
        messages.success(request, f"{name} a été supprimé(e).")
        return redirect("students:list")

    context = {"student": student}

    return render(
        request,
        "students/student_confirm_delete.html",
        context
    )