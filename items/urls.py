from django.urls import path
from . import views

app_name = 'items'

urlpatterns = [
    path('', views.home_page, name='home'),
    path('buy/<int:item_id>/', views.buy_item, name='buy_item'),
    path('item/<int:item_id>/', views.item_detail, name='item_detail'),
    path('success/', views.success_page, name='success'),
    path('cancel/', views.cancel_page, name='cancel'),
] 