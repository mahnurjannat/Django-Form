from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('',homepage,name='homepage'),
    path('info_list/',info_list,name='info_list'),
    path('add_info/',add_info,name='add_info'),
    path('edit_info<str:id>/',edit_info,name='edit_info'),
    path('delete_info<str:id>/',delete_info,name='delete_info'),

    path('dept_list/',dept_list,name='dept_list'),
    path('add_iadd_deptnfo/',add_dept,name='add_dept'),
    path('edit_dept<str:id>/',edit_dept,name='edit_dept'),
    path('delete_dept<str:id>/',delete_dept,name='delete_dept'),
]