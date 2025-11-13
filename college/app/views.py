from django.shortcuts import render, redirect
from .models import Course, Student, TeacherProfile
from django.contrib.auth.models import User, auth
from django.contrib import messages
from django.contrib.auth import login
import os
from django.contrib.auth.decorators import login_required


# Create your views here.
def course(request):
    return render(request, 'course.html')


def add_course(request):
    if request.method == 'POST':
        coursename = request.POST['course']
        fees = request.POST['fee']
        crs = Course(coursename=coursename, fees=fees)
        crs.save()
        messages.success(request, 'Course added successfully!')
        return redirect('course')


def student(request):
    crs = Course.objects.all()
    return render(request, 'student.html', {'course': crs})


def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        adrs = request.POST['address']
        age = request.POST['age']
        date = request.POST['date']
        course = request.POST['c']
        crs = Course.objects.get(id=course)
        std = Student(studentname=name, address=adrs, age=age, joiningdate=date, course=crs)
        std.save()
        messages.success(request, 'Student added successfully!')
        return redirect('show_student')


def show_student(request):
    std = Student.objects.all()
    return render(request, 'show_student.html', {'student': std})


def edit_student(request, pk):
    std = Student.objects.get(id=pk)
    crs = Course.objects.all()
    return render(request, 'edit_student.html', {'student': std, 'course': crs})


def edit(request, p):
    if request.method == 'POST':
        student = Student.objects.get(id=p)
        student.studentname = request.POST.get('name')
        student.address = request.POST.get('address')
        student.age = request.POST.get('age')
        student.joiningdate = request.POST.get('date')
        course = request.POST['c']
        crs = Course.objects.get(id=course)
        student.course = crs
        student.save()
        messages.success(request, 'Student details updated successfully!')
        return redirect('show_student')


def delete_student(request, id):
    std = Student.objects.get(id=id)
    std.delete()
    messages.success(request, 'Student deleted successfully!')
    return redirect('show_student')


@login_required(login_url='login_page')
def admin_home(request):
    return render(request, 'admin_home.html')

@login_required(login_url='login_page')
def teacher_home(request):
    teacher = TeacherProfile.objects.get(user=request.user)
    return render(request, 'teacher_home.html', {'teacher': teacher})


def show_teacher(request):
    tf = TeacherProfile.objects.all()
    return render(request, 'show_teacher.html', {'teacher': tf})


def delete_teacher(request, id):
    tf = TeacherProfile.objects.get(id=id)
    tf.delete()
    messages.success(request, 'Teacher deleted successfully!')
    return redirect('show_teacher')


def login_page(request):
    return render(request, 'login_page.html')


def login_fun(request):
    if request.method == 'POST':
        usr = request.POST['usname']
        pas = request.POST['passd']
        user = auth.authenticate(username=usr, password=pas)
        if user is not None:
            if user.is_staff:
                login(request, user)
                return redirect('admin_home')
            else:
                login(request, user)
                auth.login(request, user)
                return redirect('teacher_home')
        else:
            messages.info(request, 'Invalid Username or Password')
            return redirect('login_page')


def signup_page(request):
    courses = Course.objects.all()
    return render(request, 'signup_page.html', {'courses': courses})


def signup_user(request):
    if request.method == 'POST':
        first_name = request.POST['fname']
        last_name = request.POST['lname']
        user_name = request.POST['uname']
        address = request.POST['address']
        age = request.POST['age']
        email = request.POST['mail']
        phone = request.POST['phn']
        password = request.POST['pass']
        cpassword = request.POST['cpass']
        course = request.POST['c']
        crs = Course.objects.get(id=course)
        image = request.FILES.get('image')
        if password == cpassword:
            if User.objects.filter(username=user_name).exists():
                messages.info(request, 'This username already exists')
                return redirect('signup_page')
            elif User.objects.filter(email=email).exists():
                messages.info(request, 'This email already exists')
                return redirect('signup_page')
            elif TeacherProfile.objects.filter(phone=phone).exists():
                messages.info(request, 'This phone number already exists')
                return redirect('signup_page')
            else:
                user = User.objects.create_user(first_name=first_name, last_name=last_name,
                                                username=user_name, password=password, email=email)
                user.save()
                usr = User.objects.get(id=user.id)
                tf = TeacherProfile(address=address, age=age, phone=phone, course=crs, image=image, user=usr)
                tf.save()
                messages.success(request, 'Signup successful! You can now login.')
                return redirect('login_page')
        else:
            messages.info(request, 'Password does not match')
            return redirect('signup_page')
        return redirect('login_page')


def logout_fun(request):
    auth.logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('login_page')


def home_page(request):
    return render(request, 'home_page.html')


def profile_card(request, id):
    tf = TeacherProfile.objects.get(id=id)
    return render(request, 'profile_card.html', {'teacher': tf})


def edit_teacher(request, pk):
    tf = TeacherProfile.objects.get(id=pk)
    crs = Course.objects.all()
    return render(request, 'edit_teacher.html', {'teacher': tf, 'course': crs})


def edit_profile(request, p):
    teacher = TeacherProfile.objects.get(id=p)
    if request.method == 'POST':
        teacher.user.first_name = request.POST['fname']
        teacher.user.last_name = request.POST['lname']
        teacher.user.username = request.POST['uname']
        teacher.user.email = request.POST['mail']
        teacher.address = request.POST['address']
        teacher.age = request.POST['age']
        teacher.phone = request.POST['phone']
        teacher.course = Course.objects.get(id=request.POST['course'])
        new_image = request.FILES.get('image')

        if User.objects.filter(username=teacher.user.username).exclude(id=teacher.user.id).exists():
            messages.info(request, 'This username already exists')
            return redirect('edit_profile', p=p)

        if User.objects.filter(email=teacher.user.email).exclude(id=teacher.user.id).exists():
            messages.info(request, 'This email already exists')
            return redirect('edit_profile', p=p)

        if TeacherProfile.objects.filter(phone=teacher.phone).exclude(id=teacher.id).exists():
            messages.info(request, 'This phone number already exists')
            return redirect('edit_profile', p=p)

        if new_image:
            if teacher.image:
                os.remove(teacher.image.path)
                teacher.image = new_image

        teacher.user.save()
        teacher.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile_card', id=p)

    crs = Course.objects.all()
    return render(request, 'edit_teacher.html', {'teacher': teacher, 'course': crs})
