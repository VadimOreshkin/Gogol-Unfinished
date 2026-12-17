from django.urls import path

import stories
from stories.views import home, story_detail

urlpatterns = [
    path('', home, name='home'),
    path('stories/<slug:slug>/', story_detail, name='story_detail'),
]