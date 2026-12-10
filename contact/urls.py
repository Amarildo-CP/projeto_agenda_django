from contact import views
# Preciso antes de usar importar a 'views'
from django.urls import path


# Se eu tiver um outro 'app' com um nome 'index' tbm é só criar aqui um namespace pra esse:
app_name = 'contact'

urlpatterns = [
    path('<int:contact_id>/', views.contact, name='contact'), # Nova 'url' que vai mostrar somente o contato que eu selecionar
# O primeiro parâmetro será dinâmico (será o 'id' e eu sei que ele é inteiro)
    path('', views.index, name='index'),
# Lembrando que quanto mais específica a 'url' mais pra cima melhor ela ficar 
# Pra evitar de dar 'match' com coisas inesperadas
]
# Lembrar sempre de escolher um nome pra minha url
# Agora temos que referenciar esse 'urls' nos lugares necessários
# Temos que referenciar lá na 'urls' padrão do projeto (que está na pasta 'project')