from django_distill import distill_path
from .views import home, story_detail
from .models import Story


def get_stories():
    for story in Story.objects.all():
        yield {'slug': story.slug}


urlpatterns = [
    distill_path(
        '',
        home,
        name='home',
        distill_file='index.html',
    ),
    distill_path(
        'stories/<slug:slug>/',
        story_detail,
        name='story_detail',
        distill_func=get_stories,
    ),
]