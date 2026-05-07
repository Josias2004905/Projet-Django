import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'e_commerce.settings')
django.setup()

from django.contrib.auth.models import User

def give_admin_permissions():
    try:
        # Trouver l'utilisateur cristiano
        user = User.objects.get(username='cristiano')
        
        # Donner les permissions d'admin
        user.is_staff = True
        user.is_superuser = True
        user.save()
        
        print(f"✅ Permissions d'admin données à {user.username}")
        print(f"   - is_staff: {user.is_staff}")
        print(f"   - is_superuser: {user.is_superuser}")
        print("\n🔄 Maintenant cristiano peut accéder à l'admin Django!")
        
    except User.DoesNotExist:
        print("❌ L'utilisateur 'cristiano' n'existe pas")
        print("💡 Créez d'abord un compte avec ce nom d'utilisateur")
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == '__main__':
    give_admin_permissions()
