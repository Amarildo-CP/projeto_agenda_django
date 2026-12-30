from contact import views
# Preciso antes de usar importar a 'views'
from django.urls import path


# Se eu tiver um outro 'app' com um nome 'index' tbm é só criar aqui um namespace pra esse:
app_name = 'contact'

urlpatterns = [
    
# O primeiro parâmetro será dinâmico (será o 'id' e eu sei que ele é inteiro)
    path('search/', views.search, name='search'), # Criação da nova 'url' para a nova 'view'
    path('', views.index, name='index'),
# Lembrando que quanto mais específica a 'url' mais pra cima melhor ela ficar 
# Pra evitar de dar 'match' com coisas inesperadas
    path('contact/create/', views.create, name='create'), # Adicionar a nova 'view' que criamos
    path('contact/<int:contact_id>/detail/', views.contact, name='contact'), # Nova 'url' que vai mostrar somente o contato que eu selecionar (ler)
    #path('contact/create/', views.contact, name='contact'), # Essa será para criar um contato
# Lembrando que eu não consigo pegar um 'id' de um contato que ainda não foi criado. É o caso especial quando eu for criar um contato
# Por isso para esse caso não foi assim tão padrão e a 'url' ficou até mesmo menor (é o único que não vai ter o 'id')
    #path('contact/<int:contact_id>/update/', views.contact, name='contact'), # Para atualizar um contato
    #path('contact/<int:contact_id>/delete/', views.contact, name='contact'), # Para apagar um contato
# Lembrando que o 'delete' tem sempre que ser feito com mais cuidado (pode ser que essa url tbm fique de outra maneira)
    path('contact/<int:contact_id>/update/', views.update, name='update'), # Criação de uma outra 'url' para onde será
# Redirecionada a página depois de salvar um novo contato no formulário (com o parâmetro dinâmico)
    path('contact/<int:contact_id>/delete/', views.delete, name='delete'),

# Se eu tiver USERS (CRUD):
# Só uma ideia, por exemplo não seria 'contact_id' mas sim 'user_id'. Mas o padrão seria o mesmo
# Fica mais fácil entender o que minhas urls vão fazer só de bater o olho nelas
    #path('user/<int:contact_id>/detail/', views.contact, name='contact'),
    #path('user/create/', views.contact, name='contact'),
    #path('user/<int:contact_id>/update/', views.contact, name='contact'),
    #path('user/<int:contact_id>/delete/', views.contact, name='contact'),
# Comentei tudo porque só foi usado como exemplo de como deve ser

# Vamos criar uma nova 'url' para criar o 'user: não vamos fazer CRUD
# Vamos fazer somente um create e um update. (obviamente um read tbm)
    path('user/create/', views.register, name='register'),
# Vamos criar uma nova 'url' para 'login':
    path('user/login/', views.login_view, name='login'),
# Vamos criar uma nova 'url' para 'logout':
    path('user/logout/', views.logout_view, name='logout'),
# Criação de uma 'url' para que os usuários possam fazer 'update' dos seus dados:
# Lembrando que tem que ter um usuário logado
    path('user/update/', views.user_update, name='user_update'),

    
]
# Lembrar sempre de escolher um nome pra minha url
# Agora temos que referenciar esse 'urls' nos lugares necessários
# Temos que referenciar lá na 'urls' padrão do projeto (que está na pasta 'project')


# É bom seguir um padrão na forma com que nós organizamos nossas 'urls' 
# Para evitar problemas futuros
# O professor vai fazer várias 'urls' apontando pro mesmo local só pra dar exemplos
# Quando tenho 'páginas especiais' no meu site não encaixa mto (home, search...)
# A url do model contact é mto normal que eu faça um CRUD desses contacts por exemplo 
# Vamos acresentar 'contact/' no início e 'detail/' no fim da url
# Isso não é algo requerido, mas é recomendável
# Esse 'detail/' será pra quando eu precisar apenas ler um contato
# Quando eu não especifíco nada no fim da urls é quando eu só quero ler mesmo o que está naquele id selecionado
# Para cada ação do 'CRUD' eu vou ter um finalzinho diferente na url
# Vamos fazer um mapeamento de 'url'