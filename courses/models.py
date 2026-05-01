from django.db import models
from django.conf import settings
import csv
from django.utils import timezone
from datetime import datetime

# Create your models here.

class Assignment(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assignments',
    )
    
    @classmethod
    def create_assignment_from_csv(cls, csv_file, owner):
        # Decodes the uploaded file to a string.
        decode_file = csv_file.read().decode('utf-8').splitlines()
        # Use csv.DictReader to parse the CSV file
        reader = csv.DictReader(decode_file)
        assignments = []
        for row in reader:
            # Parse date and time
            naive_dt = datetime.strptime(
                f"{row['date']} {row['time']}",
                '"%Y-%m-%d %H:%M"'
            )
            dt = timezone.make_aware(naive_dt)
            #create assignment
            new_assignment, created = Assignment.objects.get_or_create(
                title=row['title'],
                description=row['description'],
                due_date=dt,
                owner=owner
            )
            #keep track of create assignments
            assignments.append(new_assignment)
        return assignments
    
    def __str__(self):
        return self.title
    
    
class Submission(models.Model):
    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name='submission',
    )
    
    students_name = models.CharField(max_length=100)
    
    file = models.FileField(upload_to='submission/')
    submitted_at = models.DateTimeField(auto_now_add=True)
    instructor_notified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Submission by {self.students_name} for {self.assignment}"
    
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    
    def __str__(self):
        return self.title