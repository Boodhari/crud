from django.contrib import admin
from django.urls import path 
from .views import Login_view, Logout_view, home , save_view , update_view , delete_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Login_view, name='login'),
    path('logout/', Logout_view, name='logout'),
    path('home/', home, name='home'),
    path('Add/', save_view, name='Add'),
    path('update/<int:id>/' ,update_view , name='update'),
    path('delete/<int:id>/' ,delete_view , name='delete'),
   
]
