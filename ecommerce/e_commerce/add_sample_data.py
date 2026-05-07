import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'e_commerce.settings')
django.setup()

from products.models import Product, Category

def create_sample_data():
    # Créer des catégories
    electronics = Category.objects.create(
        name="Électronique",
        description="Appareils électroniques et gadgets"
    )
    
    clothing = Category.objects.create(
        name="Vêtements",
        description="Vêtements pour hommes et femmes"
    )
    
    books = Category.objects.create(
        name="Livres",
        description="Livres de différents genres"
    )
    
    # Créer des produits
    products = [
        {
            'name': 'Smartphone iPhone 15',
            'description': 'Dernier modèle iPhone avec écran OLED et appareil photo avancé',
            'price': 999.99,
            'stock': 50,
            'category': electronics
        },
        {
            'name': 'Laptop MacBook Pro',
            'description': 'Ordinateur portable puissant pour professionnels',
            'price': 1499.99,
            'stock': 25,
            'category': electronics
        },
        {
            'name': 'T-shirt en coton',
            'description': 'T-shirt confortable en coton bio',
            'price': 19.99,
            'stock': 100,
            'category': clothing
        },
        {
            'name': 'Jean denim',
            'description': 'Jean classique de bonne qualité',
            'price': 49.99,
            'stock': 75,
            'category': clothing
        },
        {
            'name': 'Python pour les débutants',
            'description': 'Livre d\'apprentissage de la programmation Python',
            'price': 29.99,
            'stock': 30,
            'category': books
        },
        {
            'name': 'Développement Django',
            'description': 'Guide complet pour développer avec Django',
            'price': 39.99,
            'stock': 20,
            'category': books
        }
    ]
    
    for product_data in products:
        Product.objects.create(**product_data)
    
    print("Données de test créées avec succès!")
    print(f"Créé {Category.objects.count()} catégories")
    print(f"Créé {Product.objects.count()} produits")

if __name__ == '__main__':
    create_sample_data()
