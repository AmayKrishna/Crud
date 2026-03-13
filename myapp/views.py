from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Question

def home(request):
    questions = Question.objects.all()
    return render(request, "home.html", {"questions": questions})

def add_questions(request):
    if request.method == "POST":
        title = request.POST["title"]
        Question.objects.create(title=title)
        return redirect("/")
    return render(request, "add.html")

def delete_questions(request, id):
    question = Question.objects.get(id=id)
    question.delete()
    return redirect("/")

def edit_question(request, id):
    question = Question.objects.get(id=id)
    if request.method == "POST":
        question.title = request.POST["title"]
        question.save()
        return redirect("/")
    return render(request, "edit.html", {"question": question})

def complete_question(request, id):
    question = Question.objects.get(id=id)
    question.completed = True
    question.save()
    return redirect("/")