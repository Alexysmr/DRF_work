from django.urls import path

from users.views import UserListAPIView, UserRetrieveUpdateAPIView

app_name = 'users'

urlpatterns = [
    path('user/', UserListAPIView.as_view()),
    path('user/<int:pk>/', UserRetrieveUpdateAPIView.as_view()),
]