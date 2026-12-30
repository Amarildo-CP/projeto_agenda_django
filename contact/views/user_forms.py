from django.shortcuts import render, redirect
from contact.forms import RegisterForm
from django.contrib import messages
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
            return redirect('contact:index')
# Nesse caso, a página será redirecionada pro 'index' e lá no 'index' a mensagem será capturada
            
    return render(
        request, 'contact/register.html',
        {
            'form': form
        }
    )
# O parâmetro 'contact/register.html' é o meu template
# Vamos ter que passar aqui o formulário pra dentro do contexto
# Para pegar esse formulário temos que importá-lo. É o 'RegisterForm'

