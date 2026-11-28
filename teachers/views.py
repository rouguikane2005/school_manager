from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Teacher
from .forms import TeacherForm

@login_required
def teacher_list(request):
    context = {"teachers": Teacher.objects.all()}
    return render(request, "teachers/teacher_list.html", context)

def teacher_create(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)

        if form.is_valid():
            teacher = form.save()
            messages.success(request, f"{teacher} a été ajouté(e).")
            return redirect("teachers:list")

    else:
        form = TeacherForm()

    context = {
        "form": form,
        "title": "Ajouter un enseignant"
    }

    return render(request, "teachers/teacher_form.html", context)