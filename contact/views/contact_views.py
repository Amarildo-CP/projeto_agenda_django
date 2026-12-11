from django.shortcuts import render, get_object_or_404
from contact.models import Contact
from django.http import Http404

def index(request):
    # Só pra lembrar estou usando o manager
    #contacts = Contact.objects.all().order_by('-id')
# Esse modo '.all()' na verdade não é mto usado, usamos mais o 'filter'
    contacts = Contact.objects.filter(show=True).order_by('-id')[0:10]
# O que está entre [] é um fateamento, nesse caso vai pegar somente os 10 primeiros valores
# Depois vamos mudar isso porque o ideal é fazer uma paginação (já vem no django).
# Por enquando fica porque facilita o desenvolvimento do projeto, não mostra todos os 1000 contatos sempre de uma vez

    print(contacts.query) # Isso a gnt pega da 'querysets'
# Não é necessário mas da pra ver exatamente qual é a consulta que está sendo realizada na base de dados

# Posso criar uma variável externa pro nosso contexto:
    context = {
        'contacts': contacts,
        'site_title': 'Contatos - '
    }
    return render(
        request,
        'contact/index.html',
        context
    )


# Vamos criar uma nova 'view' para o novo template que vai renderizar somente 1 contato 
# Por 'url'. Eu clico no 'id' e só vai mostrar esse contato que eu cliquei em uma outra url
def contact(request, contact_id):
# Mudei o nome da variável pra não fazer confusão
# Essa busca tbm será diferente '.get()' retorna somente 1 valor
# Eu tenho sempre que cuidar pra buscar aqui algo que eu saiba que é 'uma coisa única'. O 'id' por exemplo.
    #single_contact = Contact.objects.get(pk= contact_id)
# Se esse '.get()' não encontrar nada nessa consulta que eu estou fazendo (se eu digitar algum 'id' errado que não exista)
# Ele vai lançar um erro, se ele encontrar mais de 1 valor tbm vai lançar um erro
# Sendo assim ele tem que encontrar precisamente 1 valor
# Para eu evitar que esse erro apareça no meu console posso fazer essa 'query' de uma outra forma
    #single_contact = Contact.objects.filter(pk= contact_id).first()
# Porém, como o 'filter()' só retorna uma 'queryset' que é uma lista de consultas. Eu especifico na frente com o '.first()'
# Que já vai retornar de cara 1 único valor assim como o '.get()' agora sem aparecer erros
# Porém, agora se eu digitar um valor de 'id' que não exista não vai aparecer erro mas tbm não vai aparecer nada, os valores ficam em branco
# Para corrigir isso podemos levantar uma exceção aqui dentro usando o 'Http404'.
    #if single_contact is None:
    #    raise Http404
# Dessa forma aparece 'Page not found' ao invés de os campos em branco.
# Isso é tão comum de se fazer que existe até um atalho no Django 'get_object_or_404'. Tive que importar isso
# Ou obtém um objeto ou levanta um erro 404.
# Agora vamos fazer tudo usando a forma simplificada do django:
    #single_contact = get_object_or_404(Contact.objects.filter(pk= contact_id))
# O primeiro parâmetro é sempre o 'model' (posso passar o manager '.objects' junto)
# Se eu quiser tbm consigo fazer um 'filter' caso eu tenha que fazer algo mais complexo
# Em algum momento posso precisar manipular essa consulta
# A partir do segundo parâmetro eu posso passar os valores que eu quero filtrar
    single_contact = get_object_or_404(Contact, pk= contact_id, show= True)
# Podemos deixar assim já que nessa aula não será preciso manipular essa consulta
    site_title = f'{single_contact.first_name} {single_contact.last_name} - '

    #print(single_contact.query) 

    context = {
        'contact': single_contact,
# O nome dessa chave troquei de 'contacts' para 'contact'
        'site_title': site_title
    }
    return render(
        request,
        'contact/contact.html',
        context
    )
# Lembrando que aqui vou renderizar o template que eu criei