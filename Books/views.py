from django.shortcuts import render
from rest_framework import generics
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticated
from .permissions import IsBookAdminOrReadOnly, IsReviewOwnerOrReadOnly,IsBookOwnerOrReadOnly
# from drf_spectacular.utils import extend_schema,extend_schema_view,OpenApiParameter
# from drf_spectacular.types import OpenApiTypes


# @extend_schema_view(
#     get=extend_schema(
#         summary="list of all the users",
#         request=UserSerializer,
#         responses={200: UserSerializer, 400: {"description": "Invalid data"}}
#     ),
#     post=extend_schema(
#         summary="Create User",
#         request=UserSerializer,
#         responses={201: UserSerializer}
#     ),
# )
class UserViews(generics.ListCreateAPIView):
    queryset=CustomUser.objects.all()
    serializer_class=UserSerializer



class BookView(generics.ListCreateAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    permission_classes=[IsBookAdminOrReadOnly]
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class BookDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    lookup_field='pk'
    permission_classes=[IsAuthenticated,IsBookAdminOrReadOnly,IsBookOwnerOrReadOnly]

class ReviewView(generics.ListCreateAPIView):
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    permission_classes=[IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    lookup_field='pk'
    permission_classes=[IsReviewOwnerOrReadOnly]
