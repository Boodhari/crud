from django.shortcuts import redirect, render , get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login,logout
from .forms import itemform
from .models import item
# Create your views here.
def Login_view(request):
    if request.method == 'POST':
        user=authenticate(request, 
                          username=request.POST['username'],
                          password=request.POST['password'])
        if user is not None:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')
def Logout_view(request):
    logout(request)
    return redirect('login')
  
@login_required
def home(request):
    items=item.objects.all()
    return render(request, 'home.html',{'items':items})
#Add this function to views
@login_required
def save_view(request):
    form = itemform(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request,'Add.html',{'form':form})

def update_view(request ,id):
    items=get_object_or_404(item, id=id)
    form=itemform(request.POST or None  , inistance=items)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request,'Add.html',{'form':form})
def delete_view(request , id):
    items=get_object_or_404(item, id=id)
    items.delete()
    return redirect('home.html')