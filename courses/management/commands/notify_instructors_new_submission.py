from django.core.management.base import BaseCommand
from courses.models import Submission
from django.core.mail import send_mail

class Command(BaseCommand):
    help = 'Notify instructors about new submissions'
    
    def handle(self, *args, **kwargs):
        # fetch unnotified submissions
        new_submissions = Submission.objects.filter(instructor_notified=False)
        
        # loop through submissions
        count = new_submissions.count()
        if count == 0:
            self.stdout.write(self.style.SUCCESS('No new submissions to notify instructors about.'))
            return
        
        for submission in new_submissions:
            instructor = submission.assignment.owner
            # email simulation
            send_mail(
                subject='New Submission Recieved',
                message=f'{submission.assignment.title} has a new submission from {submission.students_name}.',
                from_email="notification@test.com",
                recipient_list=[instructor.email],
            )
            
            # mark submission as notified
            submission.instructor_notified = True
            submission.save()
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully notified instructors about {count} new submission.'
                )
            )