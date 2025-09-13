from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('', views.home_view, name='home'),
    path('delete/<int:id>/', views.delete_note, name='delete_note'),
    path('move/<int:note_id>/<str:direction>/', views.move_note, name='move_note'),
    path('save_order/', views.save_order, name='save_order'),
]
