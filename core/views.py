from django.contrib.auth.decorators import login_required

from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from .forms import StudentForm


# View all students
def student_list(request):
    students = Student.objects.all()
    query = request.GET.get('q')
    if query:
        students = students.filter(name__icontains=query) # Case-insensitive search by name

    total_students = students.count() # Get the total count of students

    return render(request, 'student_list.html', {
        'students': students,
        'query': query,
        'total_students': total_students # Pass total students to the template
    })


# Add new student
@login_required

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'student_form.html', {
    'form': form,
    'student': Student
})



# View single student
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'student_detail.html', {'student': student})


# Update student
@login_required

def update_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'student_form.html', {'form': form})


# Delete student
@login_required

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')





from .models import Achievement
from .forms import AchievementForm


# Add Achievement
@login_required
def add_achievement(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES)
        if form.is_valid():
            achievement = form.save(commit=False)
            achievement.student = student
            achievement.save()
            return redirect('student_detail', pk=student.pk)
    else:
        form = AchievementForm()

    return render(request, 'achievement_form.html', {
        'form': form,
        'student': student
    })



# Update Achievement
@login_required

def update_achievement(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    student = achievement.student
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES, instance=achievement)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=student.pk)
    else:
        form = AchievementForm(instance=achievement)
    return render(request, 'achievement_form.html', {
        'form': form,
        'student': student
    })


# Delete Achievement
@login_required

def delete_achievement(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    student = achievement.student
    achievement.delete()
    return redirect('student_detail', pk=student.pk)


# Update Status (Approved/Rejected)
@login_required

def update_achievement_status(request, pk, status):
    achievement = get_object_or_404(Achievement, pk=pk)
    achievement.status = status
    achievement.save()
    return redirect('student_detail', pk=achievement.student.pk)
