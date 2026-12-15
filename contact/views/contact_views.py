from django.shortcuts import render, get_object_or_404, redirect
from contact.models import Contact
#from django.http import Http404
from django.db.models import Q
from django.core.paginator import Paginator

def index(request):
    # Só pra lembrar estou usando o manager
    #contacts = Contact.objects.all().order_by('-id')
# Esse modo '.all()' na verdade não é mto usado, usamos mais o 'filter'
    contacts = Contact.objects.filter(show=True).order_by('-id')
# O que está entre [] é um fateamento, nesse caso vai pegar somente os 10 primeiros valores
# Depois vamos mudar isso porque o ideal é fazer uma paginação (já vem no django).
# Por enquando fica porque facilita o desenvolvimento do projeto, não mostra todos os 1000 contatos sempre de uma vez
    paginator = Paginator(contacts, 10)  # Vamos já fazer a paginação de forma definitiva (substituí algumas coisas no código)
# Tudo isso está pronto no link que o prof passou nessa aula
    page_number = request.GET.get("page") # Vamos pegar o 'page' de dentro do 'get' (isso então estará na 'url')
    page_obj = paginator.get_page(page_number)

    #print(contacts.query) # Isso a gnt pega da 'querysets'
# Não é necessário mas da pra ver exatamente qual é a consulta que está sendo realizada na base de dados

# Posso criar uma variável externa pro nosso contexto:
    context = {
        'page_obj': page_obj, # Esses nomes tbm foram substituídos
        'site_title': 'Contatos - '
    }
    return render(
        request,
        'contact/index.html',
        context
    )


# Vou criar uma nova 'view':
# O que mais vai mudar nessa nova 'view' será a consulta 
def search(request):
    #search_value = request.GET['q'] # Essa chave é o 'name' do 'form'
# Vamos fazer de outra forma caso não venha nada não vai gerar erro mas sim uma 'str' vazia.
    search_value = request.GET.get('q', '').strip() # Esse segundo 'get' é do próprio dicionário do python
# Esse '.strip()' vai remover espaços que algum usuário pode digitar do começo e do fim
    #print('search_value', search_value) # Só mesmo pra mostrar que ele é um 'query dict'. Um dicionário do python
# Agora vamos fazer um filtro ao mesmo tempo vamos impedir que a pessoa envie valores vazios
# Se a pessoa não digitar nada, não completar o valor do 'q=' a página será redirecionada para o 'index'
# Assim eu tiro a pessoa da 'url' do 'search' já que ela não digitou nada
# Para isso vamos usar o 'redirect' que foi importado
    if search_value == '': # Se a pessoa não digitar nada volta pra 'home' do site
        return redirect('contact:index') # Da pra notar pela 'url'
    print(search_value) # Pra mostrar qual valor está vindo no 'search_value'

# Vamos manter o filtro que estava acrescentando outros filtros (coloquei '\' para separar por linhas)
# '__icontains' é um 'field lookups' que são mais comandos django que o prof deixou como documentação nessa aula
# Permite que eu comece digitando a busca e já apareça os nomes que tem aquelas letras que comecei a digitar
# Toda consulta que eu faço somente usando a ',' o sistema faz como se fosse 'and' e há consultas que só dão certo se for 'or'
# A não ser que AS 2 consultas tivessem o mesmo valor que eu estou buscando 
    contacts = Contact.objects\
        .filter(show=True)\
        .filter(
            Q(first_name__icontains= search_value) |
            Q(last_name__icontains= search_value) |
            Q(phone__icontains= search_value) |
            Q(email__icontains= search_value) 
        )\
        .order_by('-id')#[10:20] # Esse 'offset' pode fazer com que o valor que eu esteja buscando esteja fora (por isso vou comentá-lo)
    paginator = Paginator(contacts, 10)
    page_number = request.GET.get("page") # Vamos pegar o 'page' de dentro do 'get' (isso então estará na 'url')
    page_obj = paginator.get_page(page_number)
    #print(contacts.query) # Para ver o que realmente está buscando na consulta (mais para conferir se está correto)
    context = {
            'page_obj': page_obj,
            'site_title': 'Search - ',
            'search_value': search_value,
    }
# Vamos mantê-la carregando o mesmo arquivo do 'index.html' propositalmente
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