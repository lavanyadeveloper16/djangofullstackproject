from django.shortcuts import render,redirect

from .form import *
from .models import *


def HomePage(request):
    a={
        "name":"jagan",
       
          "say":"no",

        "number":[1,2,3,4,5],
        "marks":{
            "tamil":100,
            "english":200,
            "maths":300
 
        }
    }
    return render(request,'home.html',a)


def AboutPage(request):
    return render(request,'about.html')

def ContactPage(request):
    return render(request,'contact.html')

def ServicePage(request):
    return render(request,'service.html')

def ProductsAdd(request):
    context={
        'product_form': Product_Form()
    }

    if request.method == "POST":
       product_form=Product_Form(request.POST)
       if product_form.is_valid():
           product_form.save()
           
    return render(request,'products_add.html',context)

def AllProducts(request):
    context={
        "all_products":Product.objects.all()
    }
    return render(request,'products.html',context)



def DeleteProducts(request,id):
    selected_products=Product.objects.get(id=id)
    selected_products.delete()

    return redirect('/jagan/products/')


def ProductsUpdate(request,id):
    selected_products=Product.objects.get(id=id)
    
    context={
        "product_form":Product_Form(instance=selected_products)
    }

    if request.method == "POST":
        product_form=Product_Form(request.POST,instance=selected_products)
        
        if product_form.is_valid():
            product_form.save()
            return redirect('/jagan/products/')


    return render(request,'products_add.html',context)
