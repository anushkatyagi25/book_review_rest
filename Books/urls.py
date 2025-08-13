from django.urls import path
from .views import *

urlpatterns=[
    path('users/',UserViews.as_view()),
    path('books/',BookView.as_view()),
    path('books/<int:pk>/',BookDetailView.as_view()),
    path('reviews/',ReviewView.as_view()),
    path('reviews/<int:pk>/',ReviewDetailView.as_view())
]