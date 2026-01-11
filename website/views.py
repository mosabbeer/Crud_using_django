from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .forms import SignUpForm,AddRecordForm
from .models import Record
import requests

# Create your views here.
def home(request):
    records=Record.objects.all()
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,"You have been logged in")
            return redirect('home')
        else:
            messages.success(request,"There is some error ")
            return redirect('home')
    else:
     return render(request,'home.html',{'records':records})


def logout_user(request):
    logout(request)
    messages.success(request,"YOU Have been logged out")
    return redirect('home')
def register_user(request):
     if request.method=='POST':
         form=SignUpForm(request.POST)
         if form.is_valid():
             form.save()
             username=form.cleaned_data['username']
             password=form.cleaned_data['password1']
             user=authenticate(username=username,password=password)
             login(request,user)
             messages.success(request,"You Have been registered")
             return redirect('home')
     else:
          form=SignUpForm()
          return render(request,'resister.html',{'form':form})
     
     return render(request,'resister.html',{'form':form})

def castomer_record(request,pk):
    if request.user.is_authenticated:
        castomer_record=Record.objects.get(id=pk)

        city=castomer_record.address
        url=f'https://api.weatherapi.com/v1/current.json?key=8e1fbe9c56694a32926122723261101&q={city}&aqi=yes'
        respose=requests.get(url)
        data=respose.json()
        payload = {
    "name": data.get("location", {}).get("name", ""),
    "temp_c": data.get("current", {}).get("temp_c", ""),
    "wind_kph": data.get("current", {}).get("wind_kph", ""),
    "condition": data.get("current", {}).get("condition", {}).get("text", ""),
    "humidity": data.get("current", {}).get("humidity", ""),
    "feelslike_c": data.get("current", {}).get("feelslike_c", ""),
     }

        return render(request,'record.html',{'castomer_record':castomer_record,'payload':payload})
    else:
        messages.success(request,"You must loggedin first")
        return redirect('home')

def delete_record(request,pk):
    if request.user.is_authenticated:
     delete_it=Record.objects.get(id=pk)
     delete_it.delete()
     messages.success(request,"successfully deleted")
     return redirect('home')
    else:
         messages.success(request,"Please Login First")
         return redirect('home')

def add_record(request):
    form=AddRecordForm(request.POST or None)
    if request.user.is_authenticated:
        if request.method=="POST":
            if form.is_valid():
                add_record=form.save()
                messages.success(request,"Record added successfully")
                return redirect('home')
        return render(request,'add_record.html',{"form":form})
    else:
       messages.success(request,"Please Login first")
       return redirect('home')
    
def update_record(request,pk):
    if request.user.is_authenticated:
        current_record=Record.objects.get(id=pk)
        form=AddRecordForm(request.POST or None ,instance=current_record)
        if form.is_valid():
            form.save()
            messages.success(request,"Recorded has been updated")
            return redirect('home')
        return render(request,'update_record.html',{'form':form})
    else:
        messages.success(request,"Please Login first")
        return redirect('home')