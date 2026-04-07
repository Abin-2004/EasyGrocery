from django.shortcuts import render, redirect
from AdminApp.models import *
from webapp.models import ContactDb, RegistrationDb, CartDb, OrderDb
import razorpay


# Create your views here.
def home(request):
    categories=CategoryDb.objects.all()
    cart_count=0
    latest_products=ProductDb.objects.order_by('-id')[:8]
    uname=request.session.get('username')
    if uname:
        cart_count=CartDb.objects.filter(Username=uname).count()

    return render(request, 'Home.html', {
        'categories': categories,
         'latest_products': latest_products,
        'cart_count': cart_count,})
def about(request):
    categories=CategoryDb.objects.all()
    cart_count=0
    uname=request.session.get('username')
    if uname:
        cart_count=CartDb.objects.filter(Username=uname).count()
    return render(request, 'About.html',{
        'categories': categories,
        'cart_count': cart_count,
    })
def all_products(request):
    categories=CategoryDb.objects.all()
    products=ProductDb.objects.all()
    our_products=ProductDb.objects.order_by('-id')[:8]
    latest_products=ProductDb.objects.order_by('-id')[:3]
    cart_count=0
    uname=request.session.get('username')
    if uname:
        cart_count=CartDb.objects.filter(Username=uname).count()
    return render(request, 'All_Products.html', {
        'categories': categories,
        'products': products,
        'latest_products': latest_products,
        'our_products': our_products,
        'cart_count': cart_count,
    })
def filtered_products(request,cat_name):
    products_filtered=ProductDb.objects.filter(Category_Name=cat_name)
    return render(request, 'Filtered_products.html', {
        'products_filtered': products_filtered
    })
def single_product(request,product_id):
    single_item=ProductDb.objects.get(id=product_id)
    return render(request, 'Single_Item.html', {'single_item': single_item})
def contact(request):
    categories=CategoryDb.objects.all()
    cart_count=0
    uname=request.session.get('username')
    if uname:
        cart_count=CartDb.objects.filter(Username=uname).count()
    return render(request, 'Contact.html',{
        'categories': categories,
        'cart_count': cart_count,
    })
def services(request):
    return render(request, 'Services.html')
def sign_in(request):
    return render(request, 'Signin.html')
def sign_up(request):
    return render(request, 'Signup.html')
def cart(request):
    categories = CategoryDb.objects.all()
    cart_count = 0
    uname = request.session.get('username')
    if not uname:
        return redirect('sign_in')

    data = CartDb.objects.filter(Username=uname)

    sub_total = 0

    # Calculate subtotal from CartDb
    for item in data:
        sub_total += item.TotalPrice or 0

    # Delivery calculation
    if sub_total > 1000:
        delivery = 0
    elif sub_total > 500:
        delivery = 50
    else:
        delivery = 100

    grant_total = sub_total + delivery

    return render(request, 'Cart.html', {
        'data': data,
        'sub_total': sub_total,
        'delivery': delivery,
        'grant_total': grant_total,
        'cart_count': cart_count,
        'categories': categories,
    })
def add_to_cart(request):
    if request.method == 'POST':
        uname=request.POST.get('username')
        product=request.POST.get('proname')
        price=request.POST.get('price')
        total=request.POST.get('total')
        quantity=request.POST.get('quantity')
        pro=ProductDb.objects.filter(Product_Name=product).first()
        img=pro.Product_Image if pro else None
        obj=CartDb(Username=uname,ProductName=product,Price=price,TotalPrice=total,Quantity=quantity,ProductImage=img)
        obj.save()
        return redirect(home)
def delete_cart(request, cart_id):
    cart_item = CartDb.objects.filter(id=cart_id)
    cart_item.delete()
    return redirect(cart)


def save_contact(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')
        obj=ContactDb(Name=name,Email=email,Message=message)
        obj.save()
        return redirect(contact)
def register(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        obj=RegistrationDb(name=name,email=email,password=password,confirm_password=confirm_password)
        if RegistrationDb.objects.filter(name=name,password=password).exists():
            print("Username already exists")
            return redirect(sign_up)
        elif RegistrationDb.objects.filter(email=email).exists():
            print("Email already exists")
        else:
           obj.save()
           return redirect(sign_up)
def user_login(request):
    if request.method == 'POST':
        uname=request.POST.get('username')
        pswd=request.POST.get('password')
        if RegistrationDb.objects.filter(name=uname,password=pswd).exists():
            request.session['username']=uname
            request.session['password']=pswd
            return redirect('home')
        else:
            return redirect('sign_in')
    else:
        return redirect('sign_in')
def user_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(home)
def checkout(request):
    categories = CategoryDb.objects.all()
    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDb.objects.filter(Username=uname).count()
    data = CartDb.objects.filter(Username=request.session['username'])
    sub_total = 0
    delivery = 0
    grand_total =0
    for i in data:
        sub_total += i.TotalPrice
        if sub_total > 1000:
            delivery = 0
        elif sub_total > 500:
            delivery = 50
        else:
            delivery = 100
        grand_total = sub_total + delivery
    return render(request, "Check_Out.html", {
        'categories': categories,
        'cart_count': cart_count,
        'data':data,
        'sub_total':sub_total,
        'delivery':delivery,
        'grand_total':grand_total
    })
def update_cart_quantity(request,cart_id):
    if request.method == 'POST':
        action = request.POST.get('action')
        cart=CartDb.objects.get(id=cart_id)

        if action == "plus":
            cart.Quantity +=1
        elif action == "minus":
            if cart.Quantity > 1:
                cart.Quantity -= 1
        cart.TotalPrice=cart.Quantity*cart.Price
        cart.save()
        return redirect('cart')


def save_checkout(request):
    if request.method == "POST":
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        location = request.POST.get('location')
        state = request.POST.get('state')
        pincode = request.POST.get('pincode')
        totalprice = request.POST.get('totalprice')
        obj = OrderDb(First_Name=firstname, Last_Name=lastname, Phone=phone, Email=email,
              Address=address, Location=location, State=state, Pincode=pincode, TotalPrice=totalprice)
        obj.save()
        return redirect(payment)
def payment(request):
    categories=CategoryDb.objects.all()
    cart_total=0
    uname=request.session.get('Username')
    if uname:
        cart_total=CartDb.objects.filter(Username=uname).count()
    customer = OrderDb.objects.order_by('-id').first()
    pay = customer.TotalPrice
    amount = int(pay * 100)
    pay_str = str(amount)
    if request.method == 'POST':
        order_currency = "INR"
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({'amount': amount, 'currency': order_currency})
    return render(request, 'Payment.html', {
        'categories': categories,
        'cart_total': cart_total,
        'pay_str': pay_str,
    })
