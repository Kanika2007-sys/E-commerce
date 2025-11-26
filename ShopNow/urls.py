from django.urls import path,include
from . import views
urlpatterns=[
    path('',views.app,name="home"),
    path('category/',views.category,name="category"),
    path('product/<int:id>/',views.product,name="product"),
    path('dress/<int:id>/',views.product1,name="product1"),
    path('register/',views.register_user,name="reg"),
    path('login/',views.login_user,name="login"),
    path('logout/',views.logout_user, name='logout'),
    path('add_to_cart/<int:product_id>/',views.add_to_cart,name="add_to_cart"),
    path('cartdetail/',views.cart_detail,name="cart_detail"),
    path('removefromcart/<int:item_id>/',views.remove_from_cart,name="remove_from_cart")
]