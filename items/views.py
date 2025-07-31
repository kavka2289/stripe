import stripe
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.conf import settings
from .models import Item
import os
from dotenv import load_dotenv

load_dotenv()

# Настройка Stripe
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')


def home_page(request):

    items = Item.objects.all()
    return render(request, 'items/home.html', {'items': items})


def buy_item(request, item_id):
    try:
        item = get_object_or_404(Item, id=item_id)
        

        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': item.name,
                        'description': item.description,
                    },
                    'unit_amount': int(item.price * 100),  # Stripe использует центы
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=request.build_absolute_uri('/success/'),
            cancel_url=request.build_absolute_uri('/cancel/'),
        )
        
        return JsonResponse({'session_id': session.id})
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


def item_detail(request, item_id):

    item = get_object_or_404(Item, id=item_id)
    
    context = {
        'item': item,
        'stripe_public_key': os.getenv('STRIPE_PUBLIC_KEY'),
    }
    
    return render(request, 'items/item_detail.html', context)


def success_page(request):
    return render(request, 'items/success.html')


def cancel_page(request):

    return render(request, 'items/cancel.html')
