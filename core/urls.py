from django.urls import path

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('slides/', views.SlidesView.as_view(), name='slides'),
]
