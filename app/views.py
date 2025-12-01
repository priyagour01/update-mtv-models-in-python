from django.shortcuts import render
from .models import Student

# Create your views here.

def show_students(request):
    students = Student.objects.all()  # Fetch all records
    return render(request, "student.html", {"students": students})

