Task 4: Django Form & ORM Operations (Without ForeignKey & DateField)

Objective:

Build a Django app where users input data via HTML form and store it using ORM. Retrieve data using create(), get(), all(), and filter(). 
Models (Only CharField, IntegerField, TextField) 

Student Model:

1 name (CharField)

2 email (CharField)

3 phone (CharField)

4 address (TextField) 

Course Model:

1 title (CharField) 

2 fee (IntegerField) 

3 duration (IntegerField) 

4 instructor_name (CharField) 

Enrollment Model:

1 student_name (CharField) 

2 course_title (CharField) 

3 status (CharField) 

Task Requirements:

1. HTML Form

a) Student: name, email, phone, address 

b) Course: title, fee, duration, instructor_name 

c) Enrollment: student_name, course_title, status 

2. Store Data (create())

a) Store all data from form using Django ORM 

3. Show All Data (all())

a) Display all records in template 

4. Get Single Data (get()) 

a) Retrieve single student by id 

5. Filter Data (filter()) 

a) Filter by student name 

b) Filter by course fee > 3000 

c) Filter by status 

Submission Requirements
