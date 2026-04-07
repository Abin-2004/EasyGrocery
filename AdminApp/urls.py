from django.urls import path
from AdminApp import views


urlpatterns=[
    path('dashboard/',views.dashboard,name='dashboard'),
    path('add_products/',views.add_products,name='add_products'),
    path('display_products/',views.display_products,name='display_products'),
    path('save_products/',views.save_products,name='save_products'),
    path('delete_products/<int:product_id>/',views.delete_products,name='delete_products'),
    path('edit_products/<int:product_id>/',views.edit_products,name='edit_products'),
    path('update_products/<int:product_id>/',views.update_products,name='update_products'),


    path('',views.admin_login_page,name='admin_login_page'),
    path('admin_login/',views.admin_login,name='admin_login'),
    path('admin_logout/',views.admin_logout,name='admin_logout'),

    path('add_categories/',views.add_categories,name='add_categories'),
    path('display_categories/',views.display_categories,name='display_categories'),
    path('save_category/', views.save_category, name='save_category'),
    path('delete_category/<int:category_id>/',views.delete_category,name='delete_category'),
    path('edit_categories/<int:cat_id>/', views.edit_categories, name = "edit_categories"),
    path('update_categories/<int:cat_id>/', views.update_categories, name = "update_categories"),

    path('add_services/',views.add_services,name='add_services'),
    path('display_services/',views.display_services,name='display_services'),

    path('contact_data/',views.contact_data,name='contact_data'),


]