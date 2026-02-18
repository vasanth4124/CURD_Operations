from django.shortcuts import render,redirect
from .models import Register

# Create your views here.
def home(request):
    mydata=Register.objects.all()
    if(mydata!=''):
        return render (request,"home.html",{'datas':mydata})
    else:
        return render(request,'home.html')
def adddata(request):
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        address=request.POST['address']
        mail=request.POST['mail']
        contact=request.POST['contact']

        obj=Register()
        obj.Name=name
        obj.Age=age
        obj.Address=address
        obj.Email=mail
        obj.Contact=contact
        obj.save()
        return  redirect('home')
    return render(request,'home.html')

def updatedata(request,id):
    mydata=Register.objects.get(id=id)
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        address=request.POST['address']
        mail=request.POST['mail']
        contact=request.POST['contact']

        mydata.Name=name
        mydata.Age=age
        mydata.Address=address
        mydata.Email=mail
        mydata.Contact=contact
        mydata.save()
        return redirect('home')
    return render(request,'update.html',{'data':mydata})

def deletedata(request,id):
    mydata=Register.objects.get(id=id)
    mydata.delete()
    return redirect('home')