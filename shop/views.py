from django.shortcuts import render,redirect,HttpResponse
from .models import *
from django.contrib import messages

def home(request):
    products = product.objects.filter(trendingProduct=1)
    return render(request,"shop/index.html",{"products" :products})

def register(request):
    return render(request,"shop/register.html")

def collections(request):
    catagory=Catagory.objects.filter(status=0)
    return render(request, "shop/collections.html",{"catagory" :catagory})

def collectionsview(request,name):
    if Catagory.objects.filter(name=name, status=0):
        products = product.objects.filter(catagory__name=name)

        return render(request, "shop/products/index.html",{"products" :products,"catagory_name":name})
    else:
        messages.warning(request,"No such Catgory found")
        return  redirect('collections')
    
def product_details(request,Cname,Pname):
    if Catagory.objects.filter(name=Cname, status=0):
            if product.objects.filter(name=Pname, status=0):
             products = product.objects.filter(name=Pname,status=0).first()
             return render(request, "shop/products/productdetail.html",{"products" :products})
            
            else:
                messages.warning(request,"No such Catgory found")
                return  redirect('collections')
    else:
        messages.warning(request,"No such Catgory found")
        return  redirect('collections')
