from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserSerializer


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserSerializer


# 1️⃣ CREATE USER API
class CreateUserAPI(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


# 2️⃣ GET ALL USERS API
class GetAllUsersAPI(APIView):
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)



# class GetUserByMobileAPI(APIView):
#     def get(self, request, mobile_no):
#         try:
#             user = User.objects.get(mobile_no=mobile_no)
#         except User.DoesNotExist:
#             return Response(
#                 {"error": "User not found"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         serializer = UserSerializer(user)
#         return Response(serializer.data)


from django.shortcuts import get_object_or_404

class GetUserByMobileAPI(APIView):

    def get(self, request, mobile):
        user = get_object_or_404(User, mobile=mobile)
        serializer = UserSerializer(user)
        return Response(serializer.data)
