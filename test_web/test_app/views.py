from django.shortcuts import render, redirect
from test_app.models import test

# Create your views here.
def home(request):
    data= test.objects.all() # getting all the data from the table to django
    if request.method == 'POST':
        name = request.POST.get('name')
        number = request.POST.get('number')
        email = request.POST.get('email')
        
        test_instances = test(name=name,number=number,email=email)
        test_instances.save()
        
        return redirect('home')
    return render(request, 'home.html',{'data':data})
    #return HttpResponse("Hello, This is the new home page")
    
def edit(request,id):
    data= test.objects.get(id=id)
    if request.method == 'POST':
        name = request.POST.get('name')
        number = request.POST.get('number')
        email = request.POST.get('email')
        
        data.name = name
        data.number = number
        data.email = email
        data.save()
        
       
        return redirect('home')
    return render(request, 'edit.html',{'data':data})
    

def delete(request,id):
    data = test.objects.get(id=id)
    data.delete()
    return redirect('home')
    
