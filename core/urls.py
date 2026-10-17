from django.urls import path

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.SlidesView.as_view(), name='slides'),
]
