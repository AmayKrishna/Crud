from django.urls import path
from . import views

urlpatterns = [

    path("", views.home, name="home"),

    path("add/", views.add_questions, name="add"),

    path("delete/<int:id>/", views.delete_questions, name="delete"),

    path("edit/<int:id>/", views.edit_question, name="edit"),

    path("complete/<int:id>/", views.complete_question, name="complete"),
]