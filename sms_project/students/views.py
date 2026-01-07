from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

from .models import Student
from django.shortcuts import redirect

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            course=request.POST['course'],
            email=request.POST['email']
        )
        return redirect('/view/')
    return render(request, 'add.html')


def view_students(request):
    students = Student.objects.all()
    return render(request, 'views.html', {'students': students})

def delete_student(request, id):
    Student.objects.get(id=id).delete()
    return redirect('/view/')

def login(request):
    if request.method == "POST":
        if request.POST['username'] == "admin":
            request.session['user'] = "admin"
            return redirect('/')
    return render(request, 'login.html')





