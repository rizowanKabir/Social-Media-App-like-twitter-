from django.contrib import admin
from django.urls import path
from .import views

#Creating urlpatterns here

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('',views.One_list, name='One_list'),
    path('create/',views.One_create, name='One_create'),
    path('<int:one_id>/edit/',views.One_edit, name='One_edit'),
    path('<int:one_id>/delete/',views.One_delete, name='One_delete'),
    path('register/',views.register, name='register'),
    

] 
