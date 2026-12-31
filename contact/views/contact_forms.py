from django.shortcuts import render, redirect, get_object_or_404
from contact.models import Contact
#from django.db.models import Q
#from django.core.paginator import Paginator
from contact.forms import ContactForm
from django.urls import reverse
from django.contrib.auth.decorators import login_required


# Aqui por enquanto só precisamos copiar uma 'view' qualquer que esteja no 'contact_views.py'
# E tirar o que não será preciso
@login_required(login_url='contact:login')
def create(request):
# Criar a variável que vai lá pro 'action' do 'create.html':
    form_action = reverse('contact:create') # Aqui pra dentro eu passo a 'url' que eu quero
# Tbm é possível saber qual foi o método utilizado:
# Lembrando que no 'html' vamos ter somente 2: 'GET' e 'POST'
# Quando eu acesso a 'url' o método é GET porque eu realmente estarei somente lendo um formulário
# Se eu digitar alguma coisa no formulário e enviar o método passa a ser POST
# Normalmente aqui trabalhamos com 'if':
    #if request.method == 'POST': # Quando o método for 'POST' eu faço tudo o que está aqui abaixo
# Normalmente é salvar o formulário. Quando isso acontecer lá embaixo eu vou retornar alguma coisa
# Lembrando que ainda não estudamos o que fazer quando o método for 'POST'
# Isso só temos que fazer quando estamos trabalhando com views sendo funções
# Se as views forem classes a maioria delas tem um método específico pra isso
# Sendo assim eu vou chamar o método 'POST' ou o 'GET' na classe e não preciso fazer esse 'if'
        #print()
        #print(request.method)
        #print(request.POST.get('first_name'))
        #print()
    
    #print(request.method)
    #print(request.POST.get('first_name')) # Aqui eu coloco o 'name' que está no meu 'input'
# Isso será visível quando eu postar o formulário (vai aparecer no meu terminal)
# Se eu quiser ter outros input seria possível desde que o 'name' e o 'id' fossem outros (não podem ser os mesmos em uma mesma página)

# Colocar o formulário dentro do 'context'
# Se eu ainda não tenho nenhuma instância dessa classe do formulário eu passo a própria classe
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        context = {
            #'form': ContactForm(data= request.POST) # É já o primeiro parâmetro (nem precisava colocar o 'data')
            'form': form,
            'form_action': form_action,
        }
# Preciso tirar esse 'form' daqui porque eu preciso dele em uma variável
# Sempre que eu for utilizar um 'form' do django tem que ser dessa forma:
        if form.is_valid():
            #print('Formulário é válido!') # Isso vai aparecer no meu terminal
# Quer dizer que não tem nenhum erro no meu formulário e eu posso salvá-lo na minha base de dados
            contact = form.save(commit=False) # Para salvar o formulário (depois de ter passado pela validação)
            contact.owner = request.user # 'request.user' é o usuário logado
            contact.save()
# Agora eu redireciono a página para atualização de contato tendo o usuário 'logado' como dono do contato
# Posso salvar isso em uma variável pra usar depois se for preciso
            #contact = form.save(commit=False) # Não salva na base de dados mas essa variável 'contact' ficará na memória
            #contact = form.save()
# O 'commit' é usado para que eu use os dados para colocar mais alguma coisa
# Como nesse caso foi usado para não 'comitar' as alterações eu posso adicionar mais coisas
            #contact.show = False # Faço essa alteração
# Aqui não faz mto sentido usar esse 'commit=False', foi usado somente como exemplo do que pode ser feito
            #contact.save() # E depois salvo. Sendo que o 'show' desse contato vem como 'false'
# Depois de salvar preciso travar aqui no 'return' pra exibir outra coisa 
            #return redirect('contact:create') # Vai ficar na mesma página só que atualizada (por enquanto fica assim)
# Volta pra dentro do 'create' de novo. Por isso agora vamos redirecionar a página pra outro local
            return redirect('contact:update', contact_id= contact.pk)

    #print()
    #print(request.method)
    #print()
# Se eu passar pra esse segundo 'return' quer dizer que eu estou com algum erro no meu formulário
        return render(
            request,
            'contact/create.html', # O novo arquivo que será 'renderizado'
            context
        )
# Se não for o método 'POST' eu passo aqui pra baixo e já renderizo a página
# Estamos renderizando os mesmos formulários. A diferença é que o de cima já foi postado e o debaixo não
# O debaixo foi criado vazio, não preenche nada no formulário (fica tudo em branco quando carrego a página)
# O método dele é 'GET' e não 'POST'
    context = {
                #'form': ContactForm(data= request.POST) # É já o primeiro parâmetro (nem precisava colocar o 'data')
                'form': ContactForm(),
                'form_action': form_action,
            }
    
    return render(
                request,
                'contact/create.html', 
                context)

# CRIAÇÃO DE UMA OUTRA VIEW: 'UPDATE':
# Essa view será pra onde a página será redirecionada depois de salvar um novo contato
@login_required(login_url='contact:login')
def update(request, contact_id): # Vou ter que receber dinâmicamente o 'contact_id'
    contact = get_object_or_404(Contact, pk=contact_id, show= True, owner=request.user) # Passo o model pra dentro dessa função
# Lembrar que se eu estou buscando um contato esse contato tem que ter o 'show=True'.
# Se não passar daqui é porque teve um erro '404'. Se passar daqui vamos ter 1 contato pra trabalhar
    form_action = reverse('contact:update', args=(contact_id,))
# Para o 'args' eu to passando o parâmetro dinâmico da 'url' que criamos (pode ser 'args' ou 'kwargs')

    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES, instance=contact)
# Quando eu passo uma 'instance' para o formulário do django eu informo pra ele criar o mesmo formulário de antes
# Só que já atrelado aos dados de uma instância que já existe
# A partir do momento em que eu salvo esse formulário eu estou atualizando aquela instância que já existe

        context = {'form': form,
                    'form_action': form_action,
                    }

        if form.is_valid():
            contact = form.save()
            return redirect('contact:update', contact_id= contact.pk)

        return render(
            request,
            'contact/create.html', 
            context
                )

    context = {
        'form': ContactForm(instance=contact),
        'form_action': form_action,
                }
        
    return render(
        request,
        'contact/create.html', 
        context)

# Vamos criar a 'view' DELETE:
# Lembrando que para eu apagar um contato ele precisa existir antes e 'aparecer' pra mim
@login_required(login_url='contact:login')
def delete(request, contact_id): 
    contact = get_object_or_404(Contact, pk=contact_id, show= True, owner=request.user) 
# Se eu só fizer 'contact.delete()' eu consigo deletar o contato
# Dessa forma é mais simples mas é ruim porque apaga um contato sem nenhuma confirmação antes
# Vamos fazer outra lógica que pede pra confirmar antes de realmente deletar um contato
    #contact.delete()
    #return redirect('contact:index')
# Vamos 'renderizar' a mesma página que o usuário está (mudando o botão para um de confirmar se quer mesmo deletar)
# Preciso passar o contexto correto '{'contact': contact}'
    confirmation = request.POST.get('confirmation', 'no') # Passa a existir um 'input' com o name 'confirmation'
    print('confirmation', confirmation)
# Se não vier nenhum valor esse 'confirmation' será 'no'
# Se o 'confirmation' for 'no' eu mudo o texto do botão e crio um 'input' com confirmation YES.
    if confirmation == 'yes': # Aí sim vou fazer a ação que tinha feito antes
        contact.delete()
        return redirect('contact:index')
    return render(request, 'contact/contact.html', 
                  {
                      'contact': contact,
                      'confirmation': confirmation
                      }
                      )
