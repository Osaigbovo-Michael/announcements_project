from django import forms
from .models import Announcement

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        # created_by will be set automatically in the view
        fields = ['title', 'message']
        
        
