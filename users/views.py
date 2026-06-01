from rest_framework.generics import CreateAPIView, UpdateAPIView,DestroyAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Address
from .serializer import userSerializer, userUpdateSerializer, addressSerializer
from .task import send_welcome_mail
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate 
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken 

class registerAPIview(CreateAPIView):
    serializer_class = userSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        user = serializer.save()
        send_welcome_mail.delay(user.id)

class UpdateAPIview(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = userUpdateSerializer(request.user)
        return Response(serializer.data)

    def put(self, request):
        serializer = userUpdateSerializer(request.user, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request):
        serializer = userUpdateSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    

class createAddressView(CreateAPIView):
    serializer_class = addressSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class UpdateAddressView(UpdateAPIView):
    serializer_class = addressSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)

    def perform_update(self, serializer):
        serializer.save()

class deleteAddressApiView(DestroyAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = addressSerializer
    lookup_field = 'slug'
    

    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)
    

class LoginView(APIView):
    def post(self,request):
        email = request.data.get('email')
        password = request.data.get('password')

        user = authenticate(username=email,password=password)

        if not user:
            return Response(
                {
                    "error":"Email or Password is Incorrect"
                },
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        refresh = RefreshToken.for_user(user)
        access = refresh.access_token

        response = Response({
            "message":"Log-in Successful"
        })

        response.set_cookie(
            key="access_token",
            value=access,
            secure=True,
            httponly=True,
            samesite='Lax'
        )

        response.set_cookie(
            key="refresh_token",
            value=refresh,
            secure=True,
            httponly=True,
            samesite='Lax'
            )
        
        return response 





         