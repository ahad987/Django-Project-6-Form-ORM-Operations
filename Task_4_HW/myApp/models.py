from django.db import models

# Create your models here.
class StudentModel(models.Model):
    name = models.CharField(max_length=150)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    address = models.TextField()

    def  __str__(self):
        return f"{self.id} - {self.name}"

class CourseModel(models.Model):
    title = models.CharField(max_length=150)
    fee = models.PositiveIntegerField()
    duration = models.PositiveIntegerField()
    instructor_name = models.CharField(max_length=150)

    def __str__(self):
        return self.title
    
class EnrollmentModel(models.Model):
    student_name = models.CharField(max_length=150)
    course_title = models.CharField(max_length=150)
    status = models.CharField(max_length=50)

    def  __str__(self):
        return f"{self.student_name} - {self.course_title} - {self.status}"