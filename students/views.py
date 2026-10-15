from django.shortcuts import render

from django.http import HttpResponse


def home(resquest):
    return HttpResponse("Bienvenue dans school Manager")

def student_list(resquest):
    return HttpResponse("Liste des etudiants")

def student_detail(resquest, id):
    return HttpResponse(f"Detail de l'etudiant {id}")

# Create your views here.
