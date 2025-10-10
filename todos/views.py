from django.shortcuts import render
from .models import Todo
from .serializers import Todoserializers
from rest_framework import viewsets

class Todoviewsets(viewsets.ModelViewSet):

    queryset = Todo.objects.all()
    serializer_class = Todoserializers