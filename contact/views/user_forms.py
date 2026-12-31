from django.shortcuts import render, redirect
from contact.forms import RegisterForm, RegisterUpdateForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required
# Aqui vamos definir uma nova 'view' para renderizar o novo arquivo 'register.html':
# Lembrando que da forma que estamos estruturando o nosso projeto
# Não podemos ter 'views' de mesmo nome
# Nesse 'register' eu quero a função 'render', por isso ela tem que ser importada
def register(request):
    form = RegisterForm() # Essa variável vai pra dentro de 'form'.

# Vamos enviar uma mensagem qualquer de informação:
# Lembrando que quando eu envio uma mensagem eu preciso capturá-la em algum lugar
    #messages.info(request, 'Um texto qualquer')
    #messages.success(request, 'Um texto qualquer')
    #messages.warning(request, 'Um texto qualquer')
    #messages.error(request, 'Um texto qualquer')


    if request.method == 'POST': # Para validar 
        form =RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário registrado.')
# Depois de registrar, mostrar mensagem de sucesso eu posso já recirecionar a página:
            #return redirect('contact:index')
            return redirect('contact:login')
# Nesse caso, a página será redirecionada pro 'index' e lá no 'index' a mensagem será capturada
# Depois de criada a página de 'login' podemos redirecionar aqui para o 'login' ao invés de ser para o 'index'.           
    return render(
        request, 'contact/register.html',
        {
            'form': form
        }
    )
# O parâmetro 'contact/register.html' é o meu template
# Vamos ter que passar aqui o formulário pra dentro do contexto
# Para pegar esse formulário temos que importá-lo. É o 'RegisterForm'

# CRIAÇÃO DE UMA NOVA VIEW PARA QUE O USUÁRIO POSSA FAZER UM 'UPDATE' DOS SEUS DADOS:
# Vou precisar aqui do meu formulário por isso tenho que importá-lo (RegisterUpdateForm)
# Em algum momento eu vou ter que forçar o usuário a estar 'logado' para acessar essa view
@login_required(login_url='contact:login') # Para obrigar que o usuário esteja logado
# Se o usuário não estiver logado ele será redirecionado para (login_url='contact:login')
def user_update(request):
    form = RegisterUpdateForm(instance=request.user)# Esse é o usuário que eu estou logado (esses são os dados que serão usados)
# Precisamos antes saber se a requisição é 'POST': a checagem aqui vamos fazer invertida
    if request.method != 'POST':
        return render(
            request, 'contact/user-update.html',
            {
                'form': form
            }
        )
# Se pular esse 'render' quer dizer que o método é post:
# Sendo assim vamos criar outro 'form' (passar o 'post' pra dentro de 'data')
    form = RegisterUpdateForm(data=request.POST, instance=request.user)

# Fazer a checagem: tbm será invertida
    if not form.is_valid():
        return render(
            request, 'contact/user-update.html',
                {
                    'form': form
                }
        )
# Se passar daqui quer dizer que o formulário é válido:
    form.save()
# Vamos retornar o 'render()' de novo só pra ter uma resposta no fim das contas
    return redirect('contact:user_update') # Atualizar a página depois de tudo feito
# A página fica livre pra ser 'f5' sem reenviar esse formulário
# Aqui eu posso redirecionar pra página que eu quiser
    

# VAMOS CRIAR UMA NOVA VIEW PARA LOGIN:
# Essa nova view vai renderizar o novo template 'login.html'
# Tbm vou precisar do 'form' aqui dentro
def login_view(request):
# O primeiro parâmetro desse 'form' é diferente dos outros 'forms' que já criamos
    form = AuthenticationForm(request)
# Agora temos todo o processo de autenticação e validação desse 'form'
    if request.method == 'POST': # Significa que os dados desse formulário realmente foram enviados
        form = AuthenticationForm(request, data=request.POST) # Criação do formulário
# Essa validação abaixo não faz o 'login' de fato, é apenas uma validação do formulário 
        if form.is_valid(): # Depois de vlaidar eu pego o usuário 
            user = form.get_user() # Aqui eu vou ter qual usuário estarei trabalhando
            auth.login(request, user) # Isso é o que fará o login do meu usuário (tive que importar esse módulo)
            messages.success(request, 'Log-in feito!')
            #print('user', user) # Só mesmo pra conseguir ver qual usuário é esse
            return redirect('contact:index') # A partir do momento em que eu chego nesse 'return' o que vem abaixo 'else' fica irrelevante
        #else: não será mais preciso desse 'else' aqui
        messages.error(request, 'Log-in inválido!')

    return render(
        request, 'contact/login.html',
        {
            'form': form
        }
    )

# CRIAÇÃO DE UMA NOVA VIEW PARA 'LOGOUT':
@login_required(login_url='contact:login')
def logout_view(request):
    auth.logout(request)
# Agora preciso redirecionar para outra página:
    return redirect('contact:login')
