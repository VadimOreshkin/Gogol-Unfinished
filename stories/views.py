from django.shortcuts import render, get_object_or_404
from .models import Story

def home(request):
    stories = Story.objects.all()
    return render(request, 'stories/home.html', {'stories': stories})

def story_detail(request, slug):
    story = get_object_or_404(Story, slug=slug)
    return render(request, 'stories/story_detail.html', {'story': story})