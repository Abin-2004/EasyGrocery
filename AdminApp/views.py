from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.utils.datastructures import MultiValueDictKeyError
from AdminApp.models import CategoryDb, ProductDb
from  webapp.models import *
from django.contrib import messages

# Create your views here.
def dashboard(request):
    categories = CategoryDb.objects.count()
    products = ProductDb.objects.count()
    return render(request,'dashboard.html',{
        'categories':categories,
    'products':products,})

#PRODUCTS
def add_products(request):
    categories = CategoryDb.objects.all()
    return render(request,'Add_Products.html',{'categories':categories})
def display_products(request):
    products = ProductDb.objects.all()
    return render(request,'View_Products.html',{'products':products})
def save_products(request):
    if request.method == 'POST':
        Category_Name = request.POST.get('Category_Name')
        Product_Name = request.POST.get('Product_Name')
        Price = request.POST.get('Price')
        Description = request.POST.get('Description')
        Product_Image = request.FILES.get('Product_Image')  # SAFE
        obj = ProductDb(Category_Name=Category_Name,Product_Name=Product_Name,Price=Price, Description=Description,Product_Image=Product_Image)
        obj.save()
        messages.success(request, 'Product Added')
        return redirect('add_products')  # use URL name
def delete_products(request,product_id):
    products = ProductDb.objects.filter(id=product_id)
    products.delete()
    messages.success(request, 'Product Deleted Successfully')
    return redirect('display_products')
def edit_products(request,product_id):
    data=ProductDb.objects.get(id=product_id)
    return render(request,'Edit_Products.html',{'data':data})
def update_products(request, product_id):
    if request.method == "POST":
        Product_Name = request.POST.get('Product_Name')
        Category_Name = request.POST.get('Category_Name')
        Price = request.POST.get('Price')
        description = request.POST.get('description')

        pro = ProductDb.objects.get(id=product_id)
        pro.Product_Name = Product_Name
        pro.category_name = Category_Name
        pro.Price = Price
        pro.description = description
        if 'Product_Image' in request.FILES:
            pro.Product_image = request.FILES['Product_Image']

        pro.save()
        messages.success(request, 'Product Updated Successfully')
        return redirect(display_products)

#LOGIN
def admin_login_page(request):
    return render(request,'admin_login.html')
def admin_login(request):
    if request.method =="POST":
        uname=request.POST.get('username')
        pswd=request.POST.get('password')

        if User.objects.filter(username__contains=uname).exists():
            user=authenticate(username=uname,password=pswd)
            if user is not None:
                login(request,user)
                request.session['username']=uname
                request.session['password']=pswd

                return redirect(dashboard)
            else:
                return redirect(admin_login_page)
        else:
            return redirect(admin_login_page)
def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)

#CATEGORY
def add_categories(request):
    return render(request,'Add_Categories.html')
def display_categories(request):
    categories = CategoryDb.objects.all()
    return render(request, "View_Categories.html", {'categories': categories})
def save_category(request):
    if request.method =="POST":
        category_name=request.POST.get('category_name')
        description=request.POST.get('description')
        category_image=request.FILES['category_image']
        obj=CategoryDb(category_name=category_name,description=description,category_image=category_image)
        obj.save()
        messages.success(request,'Category Added')
        return redirect(add_categories)
def delete_category(request,category_id):
    categories=CategoryDb.objects.filter(id=category_id)
    categories.delete()
    messages.error(request,'Category Deleted successfully')
    return redirect(display_categories)
def edit_categories(request, cat_id):
    data = CategoryDb.objects.get(id=cat_id)
    return render(request, "edit_categories.html",
                  {'data':data})
def update_categories(request, cat_id):
    if request.method == "POST":
        category_name = request.POST.get('category_name')
        description = request.POST.get('description')
        cat = CategoryDb.objects.get(id=cat_id)
        cat.category_name = category_name
        cat.description = description
        if 'category_image' in request.FILES:
            cat.category_image = request.FILES['category_image']
        cat.save()
        messages.success(request,'Category Added Successfully')
        return redirect(display_categories)
#SERVICES
def add_services(request):
    return render(request,'Add_Services.html')
def display_services(request):
    return render(request, "View_Services.html")




#CONTACT

def contact_data(request):
    data = ContactDb.objects.all()
    return render(request,'Contact_Data.html',{'data':data})





