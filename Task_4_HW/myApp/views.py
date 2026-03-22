from django.shortcuts import render, redirect
from myApp.models import *

# Create your views here.
def home_page(request):

    return render(request, 'home.html')

def course_list(request):
    course_data = CourseModel.objects.all()

    course_context = {
        'coData' : course_data
    }

    return render(request, 'courses.html', course_context)

def enroll_list(request):

    enroll_Data = EnrollmentModel.objects.all()

    enroll_context = {
        'enData' : enroll_Data
    }

    return render(request, 'enrollment.html', enroll_context)

def student_list(request):
    std_data = StudentModel.objects.all()
    s_std_data = StudentModel.objects.get(id=3)
    filt_data = StudentModel.objects.filter(name = 'Abdul Bari')
    f_c_f = CourseModel.objects.filter(fee__gt = 3000)

    std_context = {
        'stData' : std_data,
        's_stData' : s_std_data,
        'f_stData' : filt_data,
        'f_cours' : f_c_f,
    }
    
    return render(request, 'students.html', std_context)

def add_student(request):

    if request.method == 'POST':
        S_name = request.POST.get('st_name')
        S_email = request.POST.get('st_email')
        S_phone = request.POST.get('st_phone')
        S_address = request.POST.get('st_address')

      # create ===========
        StudentModel.objects.create(
            name = S_name,
            email = S_email,
            phone = S_phone,
            address = S_address,
        )
        return redirect('student_list')
        
    return render(request, 'add-student.html')

def add_course(request):

    if request.method == 'POST':
        cou_title = request.POST.get('c_title')
        cou_fee = request.POST.get('c_fee')
        cou_duration = request.POST.get('c_duration')
        cou_instructor = request.POST.get('c_instructor')

        CourseModel.objects.create(
            title = cou_title,
            fee = cou_fee,
            duration = cou_duration,
            instructor_name = cou_instructor
        )
        return redirect('course_list')

    return render(request, 'add-course.html')

def new_enroll(request):
    
    if request.method == 'POST':
        std_name = request.POST.get('s_name')
        cou_title = request.POST.get('c_title')
        en_status = request.POST.get('e_status')

        EnrollmentModel.objects.create(
            student_name = std_name,
            course_title = cou_title,
            status = en_status
        )
        return redirect('enroll_list')
    return render(request, 'new-enroll.html')

def single_student(request):
    s_std_data = StudentModel.objects.get(id=3)

    s_std_context = {
        's_stData' : s_std_data
    }
    
    return render(request, 'single-stud.html', s_std_context)

#def  filter_data(request):

#def filt_co_fee(request):

def filter_data(request):
    filt_data = StudentModel.objects.filter(name = 'Abdul Bari')
    f_c_f = CourseModel.objects.filter(fee__gt = 3000)
    active_enroll = EnrollmentModel.objects.filter(status = 'Active')

    filter_context = {
        'f_stData' : filt_data,
        'f_cours' : f_c_f,
        'status_info' : active_enroll,
    }

    return render(request, 'filter_by.html', filter_context)