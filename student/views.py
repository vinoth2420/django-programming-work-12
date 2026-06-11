from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.db.models import Q


# Create your views here.

#def student_list(request):
    #students = Student.objects.all()
    #return render(request, 'student_list.html', {'students': students})

def student_list(request):
    query = request.GET.get('q')
    students = Student.objects.all()

    if query:
        # Search by name (you can expand to roll/email too)
        students = students.filter(Q(name__icontains=query))

        # If exactly one student matches, redirect to detail page
        if students.count() == 1:
            student = students.first()
            return redirect('student_detail', pk=student.id)

    total_students = students.count()
    total_courses = students.values_list('course', flat=True).distinct().count()

    return render(request, 'student_list.html', {
        'students': students,
        'total_students': total_students,
        'total_courses': total_courses,
    })


def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            roll_number=request.POST['roll_number'],
            name=request.POST['name'],
            email=request.POST['email'],
            course=request.POST['course'],
            date_of_birth=request.POST['dob']
        )
        return redirect('student_list')
    return render(request, 'add_student.html')

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.roll_number = request.POST['roll_number']
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.date_of_birth = request.POST['dob']
        student.save()
        return redirect('student_list')
    return render(request, 'edit_student.html', {'student': student})

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')

import csv
from django.http import HttpResponse

def export_students_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'
    writer = csv.writer(response)
    writer.writerow(['Roll Number', 'Name', 'Email', 'Course', 'DOB'])
    for student in Student.objects.all():
        writer.writerow([student.roll_number, student.name, student.email, student.course, student.date_of_birth])
    return response

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'student_detail.html', {'student': student})
