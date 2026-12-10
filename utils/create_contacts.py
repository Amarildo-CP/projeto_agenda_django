import os
import sys
from datetime import datetime
from pathlib import Path
from random import choice

import django
from django.conf import settings

DJANGO_BASE_DIR = Path(__file__).parent.parent
# Aqui eu estou pegando o caminho deste arquivo onde estamos 'Path(__file__)', volto uma pasta 'utils' 
# E volto mais 1 pasta 'pasta raíz do projeto'
# Isso foi feito porque vamos ter que importar pra trás dessa pasta em que estamos
NUMBER_OF_OBJECTS = 1000 # Número de objetos que serão gerados

sys.path.append(str(DJANGO_BASE_DIR)) # O python agora procura coisas pra trás, o que não é mto comum
os.environ['DJANGO_SETTINGS_MODULE'] = 'project.settings' # Isso tem que ser feito sempre que eu for executar o django
# Sem ser pelo 'manage.py' (é uma configuração). O manage.py configura essa mesma variável
settings.USE_TZ = False # Correção de um erro de timezone (mesmo não importando mto)
# Assim ele só fica 'False' aqui e não no projeto inteiro

django.setup() # Inicia o django antes de começar o meu script


# O script só começa aqui
if __name__ == '__main__':
    import faker

    from contact.models import Category, Contact
# Tudo o que foi feito com relação às pastas lá em cima foi pra poder usar esses models aqui

    Contact.objects.all().delete() # Deleta todos os contatos já existentes
    Category.objects.all().delete() # Deleta todas as categorias já existentes

    fake = faker.Faker('pt_BR') # Configuração pra tentar ficar com o Português do Brasil (somente o que der)
    categories = ['Amigos', 'Família', 'Conhecidos'] # Tem que ser criadas PRIMEIRO caso eu queira usar nos contatos

    django_categories = [Category(name=name) for name in categories] # List Comprehension gerando as categorias pré definidas acima
# Por enquanto só estou gerando essas categorias, ainda não estou salvando nada

    for category in django_categories:
        category.save() # Faço o 'for' no 'django_categories' e salvo 1 por 1 na base de dados

    django_contacts = [] # Os contatos criados abaixo serão salvos aqui nessa lista

    for _ in range(NUMBER_OF_OBJECTS): # Um 'for' no número de objetos
        profile = fake.profile() # Gera um dicionário com perfil fake com várias informações
        email = profile['mail'] # Peguei do 'profile' acima
        first_name, last_name = profile['name'].split(' ', 1) # Peguei do 'profile' acima
        phone = fake.phone_number() # Esse 'phone_number()' tbm está no 'faker'
        created_date: datetime = fake.date_this_year() # Só vai gerar datas aleatórias do ano em que eu estou
        description = fake.text(max_nb_chars=100) # É um 'random_text'. Vai gerar um texto de no máximo 100 palavras
        category = choice(django_categories) # Vai escolher aleatoriamente 1 categoria p cada contato

        django_contacts.append(
            Contact(
                first_name=first_name,
                last_name=last_name,
                phone=phone,
                email=email,
                created_date=created_date,
                description=description,
                category=category,
            )
        ) # Aqui eu estou somente salvando na memória os contatos, não estou criando ainda

    if len(django_contacts) > 0: # Basicamente para checar se existem mesmo os contatos
        Contact.objects.bulk_create(django_contacts) # Realmente cria os contatos que foram salvos acima. Como se fosse o '.save()'

# Esse '.bulk_create' me permitiria fazer tudo de uma só vez
# Aqui não deu certo porque vou utilizar as categorias nos contatos
# Tenta salvar os contatos antes de salvar as categorias e gerou erros