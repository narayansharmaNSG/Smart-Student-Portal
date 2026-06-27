
from .models import Student 
from django.shortcuts import render,redirect,get_object_or_404

def home(request):
    return render(request,'account/home.html')

def student_list(request):
    students=Student.objects.all()
    search=request.GET.get('search')
    if search:
        students=Student.objects.filter(name__icontains=search)
    context={
            'students':students,
        }
    return render(request,'account/student_list.html',context)

def add_student(request):
    if request.method=="POST":
        name= request.POST.get('name')
        roll_number= request.POST.get('roll_number')
        email= request.POST.get('email')
        course= request.POST.get('course')
        phone= request.POST.get('phone')
        Student.objects.create(name=name,
                               roll_number=roll_number,
                               email=email,
                               course=course,
                               phone=phone)
        return redirect('student_list')
    return render(request,'account/add_student.html')

def edit_student(request,id):
    student=get_object_or_404(Student,id=id)
    if request.method=="POST":
        student.name= request.POST.get('name')
        student.roll_number= request.POST.get('roll_number')
        student.email= request.POST.get('email')
        student.course= request.POST.get('course')
        student.phone= request.POST.get('phone')
        student.save()
        return redirect('student_list')
    return render(request,'account/edit_student.html',{'student':student})

def delete_student(request,id):
    student=get_object_or_404(Student,id=id)
    student.delete()
    return redirect('student_list')

def dashboard(request):
    total_students=Student.objects.count()
    total_courses=Student.objects.values('course').distinct().count()
    recent_students=Student.objects.all().order_by('-id')[:5]
    context={
    'total_students':total_students,
    'total_courses':total_courses,
    'recent_students':recent_students
    }
    return render(request,'account/dashboard.html',context)



