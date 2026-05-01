from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class HomePageView(TemplateView):
    template_name = 'web/home.html'
    # def get(self, request):
    #     return render(request, 'web/home.html')
    
    