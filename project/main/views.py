from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Student
from .forms import CourseForm, StudentForm
from django.contrib.auth.models import User



def index(request):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        'courses':courses,
        'students': students,
        'users': User.objects.all().count()
    }

    return render(request, 'main/index.html', context)

def course_students(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    students = Student.objects.filter(course=course)

    context = {
        'course':course,
        'students': students
    }

    return render(request,'course_students.html' ,context)

def student_detail(request, student_id ):
    student = get_object_or_404(Student, id=student_id)

    context = {
        'student': student,
    }

    return render(request, 'detail.html', context)

def create_course(request):

    if request.method == 'POST':
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = CourseForm()


    context = {
        'form':form
    }

    return render(request, 'create_course.html', context)


def create_student(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = StudentForm()

    context = {
        'form': form
    }

    return render(request, 'create_student.html',context)


def update_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = StudentForm(instance=student)

    context = {
        'form': form
    }

    return render(request, 'update_student.html', context)




