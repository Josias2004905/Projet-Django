import os
import django
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont
import io

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'e_commerce.settings')
django.setup()

from products.models import Product, Category

def create_placeholder_image(text, color=(100, 150, 200), size=(300, 300)):
    """Crée une image placeholder simple"""
    img = Image.new('RGB', size, color)
    draw = ImageDraw.Draw(img)
    
    # Ajouter le texte au centre
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Calculer la position du texte pour le centrer
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2
    
    draw.text((x, y), text, fill=(255, 255, 255), font=font)
    
    # Convertir en bytes
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    
    return img_bytes

def add_images_to_products():
    """Ajoute des images aux produits existants"""
    products = Product.objects.all()
    
    # Couleurs différentes pour différentes catégories
    colors = {
        'Électronique': (50, 50, 50),
        'Vêtements': (150, 100, 200),
        'Livres': (200, 150, 100),
        'default': (100, 150, 200)
    }
    
    for product in products:
        if not product.image:  # Seulement si pas déjà d'image
            # Obtenir la couleur en fonction de la catégorie
            color = colors.get(product.category.name, colors['default']) if product.category else colors['default']
            
            # Créer l'image
            img_bytes = create_placeholder_image(product.name, color)
            
            # Sauvegarder l'image
            filename = f"{product.name.replace(' ', '_').replace('/', '_')}.jpg"
            product.image.save(filename, ContentFile(img_bytes.read()))
            product.save()
            
            print(f"Image ajoutée pour: {product.name}")
    
    print(f"\n{products.count()} produits mis à jour avec des images!")

if __name__ == '__main__':
    add_images_to_products()
