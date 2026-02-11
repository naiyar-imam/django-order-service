from django.urls import path
from .views import GetAllUsersAPI, GetUserByMobileAPI,CreateUserAPI

urlpatterns = [
    path("users/create/", CreateUserAPI.as_view()),
    path("users/", GetAllUsersAPI.as_view(), name="get-all-users"),
    path('users/<str:mobile>/', GetUserByMobileAPI.as_view()),

]
