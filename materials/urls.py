from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import CourseViewSet, LessonListCreateAPIView, LessonRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('lesson/', LessonListCreateAPIView.as_view()),
    path('lesson/<int:pk>/', LessonRetrieveUpdateDestroyAPIView.as_view()),
    ]


router = DefaultRouter()
router.register('course', CourseViewSet)
urlpatterns += router.urls
