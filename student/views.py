from django.shortcuts import render, redirect
from .models import Student   # ✅ fixed
from .forms import StudentForm

# Read
def student_list(request):
    students = Student.objects.all()   # ✅ fixed
    return render(request, 'students/list.html', {'students': students})

# Create
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/form.html', {'form': form})

# Update
def update_student(request, id):
    student = Student.objects.get(id=id)   # ✅ fixed

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/form.html', {'form': form})

# Delete
def delete_student(request, id):
    student = Student.objects.get(id=id)   # ✅ fixed
    student.delete()
    return redirect('student_list')