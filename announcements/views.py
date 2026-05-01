from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Announcement
from .forms import AnnouncementForm
from django.views import View
from django.views.generic import ListView, FormView
from django.utils.decorators import method_decorator
from django.contrib.auth.mixins import LoginRequiredMixin
from core.mixins import IsTeacherRoleMixin

# Create your views here.

def is_teacher(user):
    # the user object is passed in here by the decorator
    return user.role == 'teacher' 

#@method_decorator(login_required, name='dispatch')
class AnnouncementListView(LoginRequiredMixin, ListView):
    model = Announcement
    template_name = 'announcements/announcement_list.html'
    context_object_name = 'annpuncements'
    ordering = ['-created_at']
    
# this will restrict access to only users that pass the is_teacher test
# it will redirect to the login page if the user does not have permission.

# @method_decorator(login_required, name='dispatch')
# @method_decorator(user_passes_test(is_teacher, login_url='login'), name='dispatch')
class CreateAnnouncementView(LoginRequiredMixin, IsTeacherRoleMixin, FormView):
    template_name = 'announcements/create_announcement.html'
    form_class = AnnouncementForm
    success_url = '/announcements/'

    def form_valid(self, form):
        announcement = form.save(commit=False)
        announcement.created_by = self.request.user
        announcement.save()
        return super().form_valid(form)