from django.shortcuts import render , get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product , Category

# Create your views here.
def product_list(request):
    # Filtrer seulement les produits qui ont une image
    products = Product.objects.filter(image__isnull=False).exclude(image='')
    categories = Category.objects.all()
    print(f"DEBUG: Found {products.count()} products with images")  # Debug
    for product in products[:3]:  # Debug first 3 products
        print(f"DEBUG: Product - {product.name} ({product.price}€)")
    return render(request, 'product_list.html', {'products': products, 'categories': categories})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category_list.html', {'categories': categories})

def category_detail(request, pk):
    category = get_object_or_404(Category, id=pk)
    # Filtrer seulement les produits avec une image
    products = category.products.filter(image__isnull=False).exclude(image='')
    return render(request, 'category_detail.html', {'category': category, 'products': products})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # Récupérer le panier depuis la session
    cart = request.session.get('cart', {})
    
    # Ajouter ou mettre à jour le produit dans le panier
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': str(product.price),
            'quantity': 1,
            'image': product.image.url if product.image else None
        }
    
    # Sauvegarder le panier dans la session
    request.session['cart'] = cart
    request.session.modified = True
    
    messages.success(request, f"'{product.name}' a été ajouté à votre panier!")
    
    return redirect('product_list')

@login_required
def cart(request):
    # Récupérer le panier depuis la session
    cart_items = request.session.get('cart', {})
    
    # Calculer le total
    total = 0
    items = []
    for product_id, item in cart_items.items():
        subtotal = float(item['price']) * item['quantity']
        total += subtotal
        items.append({
            'id': product_id,
            'name': item['name'],
            'price': item['price'],
            'quantity': item['quantity'],
            'subtotal': subtotal,
            'image': item.get('image')
        })
    
    context = {
        'cart_items': items,
        'total': total,
        'count': sum(item['quantity'] for item in cart_items.values())
    }
    
    return render(request, "cart.html", context)

@login_required
def remove_from_cart(request, product_id):
    # Récupérer le panier depuis la session
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        product_name = cart[str(product_id)]['name']
        del cart[str(product_id)]
        
        # Sauvegarder le panier mis à jour
        request.session['cart'] = cart
        request.session.modified = True
        
        messages.success(request, f"'{product_name}' a été retiré de votre panier!")
    
    return redirect('cart')

@login_required
def clear_cart(request):
    # Vider complètement le panier
    request.session['cart'] = {}
    request.session.modified = True
    
    messages.success(request, "Votre panier a été vidé!")
    
    return redirect('cart')