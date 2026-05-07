from django.contrib.auth.models import User

# Vérifier si un superutilisateur admin existe
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Superutilisateur 'admin' créé avec succès!")
else:
    print("Superutilisateur 'admin' existe déjà")
