from django.shortcuts import render,redirect
from django.http import HttpResponse
from.models import *
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login,logout as auth_logout

# Create your views here.
def home(request):
    # return HttpResponse("<h1>This is home page</h1>")
    tb=Tourbook.objects.all()
    p=Package.objects.all()
    return render(request,'home.html',{'tb':tb,'p':p})

def about(request):
    #return HttpResponse("<h1>This is about page</h1>")
    return render(request,'about.html')
def contact(request):
    #return HttpResponse("<h1>This is contact page</h1>")
    return render(request,'contact.html')

def package(request):
    p=Package.objects.all()
    #return HttpResponse("<h1>Packages page</h1>")
    return render(request,'package.html',{'p':p})
def tdetails(request):
    return render(request,'tdetails.html')
def book(request):
    try:
        if request.method=='POST':
            t=Tourbook()
            t.name=request.POST['name']
            t.email=request.POST['email']
            t.phone=request.POST['phone']
            t.tour_name=request.POST['tname']
            t.price=request.POST['price']
            t.address=request.POST['address']
            t.save()
            messages.success(request,"Thank you for booking tours")
            return redirect('/home/')
        else:
            return render(request,'book.html')
    except Exception as e:
        return HttpResponse(e)


def delete(request,id):
    d=Tourbook.objects.get(id=id)
    d.delete()
    messages.success(request,'Data Deleted')
    return redirect('/home/')

def edit(request,id):
    e=Tourbook.objects.get(id=id)
    return render(request,'edit.html',{'e':e})

def update(request,id):
    try:
        if request.method=='POST':
            name=request.POST['name']
            email=request.POST['email']
            phone=request.POST['phone']
            tname=request.POST['tname']
            price=request.POST['price']
            address=request.POST['address']
            t=Tourbook.objects.get(id=id)
            t.name=name 
            t.email=email
            t.phone=phone
            t.tour_name=tname
            t.price=price 
            t.address=address 
            t.save()
            messages.success(request,"data updated Successfully")
            return redirect('/home/')
        else:
            return render(request,'edit.html')
    except Exception as e:
        return HttpResponse(e) 

def login(request):
    try:
        if request.method=='POST':
            phone=request.POST['username']
            password=request.POST['password']
            user=authenticate(request,username=phone,password=password)
            if user is not None:
                auth_login(request,user)
                messages.success(request,'Login Successfully')
                return redirect('/home/')
            else:
                messages.error(request,'Invalid username or password')
                return redirect('/login/')
        return render(request,'auth/login.html')
    except Exception as e:
        return HttpResponse(e)



    

def signup(request):
    try:
        if request.method=='POST':
            fullname=request.POST['fullname']
            email=request.POST['email']
            phone=request.POST['phone']
            password=request.POST['password']
            cpassword=request.POST['cpassword']
            address=request.POST['address']

            phone_check=User.objects.filter(username=phone).exists()
            email_check=User.objects.filter(email=email).exists()

            if phone_check==True:
                messages.error(request,"phone number already exists!!")
                return redirect('/signup/')
            if email_check==True:
                messages.error(request,'This Email already Exists')
                return redirect('/signup/')
            elif len(phone)!=10:
                messages.error(request,'phone number should be 10 digit')
                return redirect('/signup/')
            
            if password!=cpassword:
                messages.error(request,'Password did not matched!')
                return redirect('/signup/')
            else:
                user=User.objects.create_user(username=phone,email=email,password=cpassword)
                user.fullname=fullname
                user.address=address
                user.save()
                messages.success(request,"your accunt has been created Successfully")
                return redirect('/login/')
        return render(request,'auth/signup.html')
    except Exception as e:
        return HttpResponse(e)


def logout(request):
    auth_logout(request)
    messages.success(request,'Logout Successfully')
    return redirect('/login/')



   



