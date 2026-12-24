from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Registration
# Create your views here.

from django.contrib import admin
from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'roll',
        'phone',
        'branch',
        'year',
    )

    search_fields = (
        'name',
        'email',
        'roll',
    )

    list_filter = (
        'branch',
        'year',
    )

    ordering = ('id',)


def registration(request):
    if request.method == "POST":
        name= request.POST.get('name')
        email= request.POST.get('email')
        roll= request.POST.get('roll_number')
        phone= request.POST.get('phone')
        branch= request.POST.get('branch')
        year= request.POST.get('academic_year')
        password=request.POST.get('password')
        confirm=request.POST.get('confirm_password')
        
        Registration.objects.create(
            name=name,
            email=email,
            roll=roll,
            phone=phone,
            branch=branch,
            year=year,
            password=password,
            confirm=confirm
        )
        return redirect('login/')
    return render(request, 'registrations/registration.html')
def login(request):
    if request.method == "POST":
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        student = Registration.objects.filter(
            email__iexact=email,
            password=password
        ).first()
        if student:
            request.session['student_id']=student.id
            return render(request, 'registrations/home.html', {'student':student})
        else:
            return HttpResponse("Invalid Email or Password")
    return render(request, 'registrations/login.html')


def profile(request):

    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('login')

    student = Registration.objects.get(id=student_id)

    if request.method == 'POST':

        roll = request.POST.get('roll_number', '').strip()

        if not roll:
            return render(request, 'registrations/profile.html', {
                'student': student,
                'error': 'Roll Number cannot be empty!'
            })

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.roll = int(roll)
        student.phone = request.POST.get('phone')
        student.branch = request.POST.get('branch')
        student.year = request.POST.get('academic_year')

        student.save()

        return redirect('profile')

    return render(request, 'registrations/profile.html', {
        'student': student
    })
