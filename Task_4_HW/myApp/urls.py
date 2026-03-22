from django.urls import path
from myApp.views import *

urlpatterns = [
    path('',home_page, name='home_page'),
    path('stud/', student_list, name='student_list' ),
    path('add-std/', add_student, name='add_student' ),
    path('course/', course_list, name='course_list' ),
    path('enrolled/', enroll_list, name='enroll_list' ),
    path('add-course/', add_course, name='add_course' ),
    path('new-enroll/', new_enroll, name='new_enroll' ),
    path('sg_std/', single_student, name='single_student' ),
    path('flt_data/', filter_data, name='filter_data' ),
]
