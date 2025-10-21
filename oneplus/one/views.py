from django.shortcuts import render 
from .models import one 
from .forms import OneForm,UserRegistrationForm  
from django.shortcuts import get_object_or_404,redirect
from django.contrib.auth.decorators import login_required 
from django.contrib.auth import login

# Create your views here.

def index (request):
    return render (request, 'index.html')

def One_list(request):
    Ones = one.objects.all().order_by('-created_at')
    return render(request, 'One_list.html',{'Ones':Ones})

@login_required
def One_create(request):
    if request.method == "POST":
        form = OneForm(request.POST, request.FILES)
        if form.is_valid():
            One = form.save(commit=False)
            One.user = request.user
            One.save()
            return redirect('One_list')
    else:
        form = OneForm()
    return render(request,'one_form.html', {'form':form})    # issues-1 (one/One)

@login_required
def One_edit(request, one_id):
    One = get_object_or_404(one, pk=one_id, user=request.user)
    if request.method == "POST":
      form = OneForm(request.POST, request.FILES, instance=One) #issues-3 (instance=one/One)
      if form.is_valid():
          One = form.save(commit=False)
          One.user = request.user
          One.save()
          return redirect('One_list')
    else:
        form = OneForm(instance=One)
    return render(request,'one_form.html', {'form':form})    # issues-2 (one/One)  

@login_required
def One_delete(request, one_id):
    One = get_object_or_404(one, pk=one_id, user=request.user)
    if request.method == "POST":
        One.delete()
        return redirect('One_list')  
    return render(request,'one_confirm_delete.html', {'One':One})   #issues-4 (One/one) 

def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('One_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form':form})    

