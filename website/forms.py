from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Record

class SignUpForm(UserCreationForm):
    email=forms.EmailField(label="",widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Email Address'}))
    first_name=forms.CharField(label="",max_length=50,widget=forms.TextInput(attrs={'class':'form-control','placeholder':'First name'}))
    last_name=forms.CharField(label="",widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Last name'}))

    class Meta:
        model=User
        fields=('username','first_name','last_name','email','password1','password2')

class AddRecordForm(forms.ModelForm):
    first_name=forms.CharField(required=True,widget=forms.widgets.TextInput(attrs={"placeholder":"first_name","class":"form-control"}),label="")
    last_name=forms.CharField(required=True,widget=forms.widgets.TextInput(attrs={"placeholder":"last_name","class":"form-control"}),label="")
    email=forms.CharField(required=True,widget=forms.widgets.TextInput(attrs={"placeholder":"email","class":"form-control"}),label="")
    phone=forms.CharField(required=True,widget=forms.widgets.TextInput(attrs={"placeholder":"phone","class":"form-control"}),label="")
    address=forms.CharField(required=True,widget=forms.widgets.TextInput(attrs={"placeholder":"address","class":"form-control"}),label="")
    city=forms.CharField(required=True,widget=forms.widgets.TextInput(attrs={"placeholder":"city","class":"form-control"}),label="")
    Zipcode=forms.CharField(required=True,widget=forms.widgets.TextInput(attrs={"placeholder":"Zipcode","class":"form-control"}),label="")

    class Meta:
        model=Record
        exclude=("user",)