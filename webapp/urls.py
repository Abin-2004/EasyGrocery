from django.urls import path
from webapp import views

urlpatterns = [
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('our_products/',views.all_products,name='our_products'),
    path('filtered_products/<cat_name>/',views.filtered_products,name='filtered_products'),
    path('single_product/<int:product_id>/',views.single_product,name='single_product'),
    path('contact/',views.contact,name='contact'),
    path('sign_in/', views.sign_in, name='sign_in'),
    path('sign_up/',views.sign_up,name='sign_up'),
    path('save_contact/',views.save_contact,name='save_contact'),
    path('services/',views.services,name='services'),
    path('register/',views.register,name='register'),
    path('user_login/',views.user_login,name='user_login'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('cart/',views.cart,name='cart'),
    path('add_to_cart/',views.add_to_cart,name='add_to_cart'),
    path('delete_cart/<int:cart_id>/',views.delete_cart,name='delete_cart'),
    path('checkout/',views.checkout,name='checkout'),
    path('save_checkout/', views.save_checkout, name='save_checkout'),
    path('payment/',views.payment,name='payment'),
    path('update_cart_quantity/<int:cart_id>/',views.update_cart_quantity,name='update_cart_quantity'),
]