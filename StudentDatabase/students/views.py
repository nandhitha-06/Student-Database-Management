from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Student


# LOGIN
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password!')

    return render(request, 'login.html')


# SIGNUP
def user_signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
            return redirect('signup')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'Account created successfully! Please login.')
        return redirect('login')

    return render(request, 'signup.html')


# LOGOUT
def user_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('login')


# DASHBOARD
def dashboard(request):
    total_students = Student.objects.count()

    total_departments = (
        Student.objects.values('department').distinct().count()
    )

    students = Student.objects.order_by('-id')[:5]

    return render(request, 'dashboard.html', {
        'total_students': total_students,
        'total_departments': total_departments,
        'students': students,
    })


# ADD STUDENT
def add_student(request):
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        gender = request.POST.get('gender')
        department = request.POST.get('department')
        year = request.POST.get('year')
        dob = request.POST.get('dob')
        address = request.POST.get('address')

        try:
            Student.objects.create(
                student_id=student_id,
                name=name,
                email=email,
                phone=phone,
                gender=gender,
                department=department,
                year=year,
                dob=dob,
                address=address
            )

            messages.success(request, 'Student added successfully!')
            return redirect('dashboard')

        except Exception:
            messages.error(request, 'Unable to add student. Check the details.')

    return render(request, 'add_student.html')


# STUDENT LIST
def student_list(request):
    students = Student.objects.all().order_by('-id')

    search = request.GET.get('search')

    if search:
        students = students.filter(name__icontains=search)

    return render(request, 'student_list.html', {
        'students': students,
    })


# STUDENT PROFILE VIEW
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)

    return render(request, 'student_detail.html', {
        'student': student
    })


# EDIT STUDENT
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.student_id = request.POST.get('student_id')
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.gender = request.POST.get('gender')
        student.department = request.POST.get('department')
        student.year = request.POST.get('year')
        student.dob = request.POST.get('dob')
        student.address = request.POST.get('address')

        student.save()

        messages.success(request, 'Student updated successfully!')
        return redirect('student_list')

    return render(request, 'edit_student.html', {
        'student': student
    })


# DELETE STUDENT
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')

    return redirect('student_list')


# CUSTOM ADMIN DASHBOARD
@staff_member_required
def admin_dashboard(request):
    total_students = Student.objects.count()

    total_departments = (
        Student.objects.values('department').distinct().count()
    )

    students = Student.objects.order_by('-id')[:5]

    return render(request, 'admin_dashboard.html', {
        'total_students': total_students,
        'total_departments': total_departments,
        'students': students,
    })