from django.core.exceptions import ValidationError
from django import forms
from . import models
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import password_validation
# VAMOS CRIAR UM FORMULÁRIO AQUI E DEPOIS MOVÊ-LO PARA OUTRO ARQUIVO: ESSE JÁ É O ARQUIVO DEFINITIVO 
# Para criar um formulário eu crio a minha própria classe:
# Não precisamos criar um form do zero aqui pq já temos os campos lá do model
# Então vamos criar um form baseado no model
class ContactForm(forms.ModelForm):
# Vamos mudar o 'widget' do campo 'picture':
# Vou aceitar qualquer imagem que eu receber aqui no 'accept'
        picture = forms.ImageField(
                widget=forms.FileInput(
                        attrs={
                                'accept': 'image/*',
                        }
                ),
                required=False
        )
# Existe tbm outra forma de mexer com 'widgets'
# Eu posso criar campos no meu 'form' como tbm pegar campos que já existem   
# Exatamente como fazemos no 'models.py'
# Dessa forma eu já estou mexendo no campo inteiro, eu poderia usar outras coisas 
# Posso passar várias outras coisas quando eu estiver recriando o campo
# Eu coloco coisas diferentes das que estão no meu model
# ABAIXO ERA SÓ UM EXEMPLO, POR ISSO COMENTEI
        #first_name = forms.CharField(
        #        widget = forms.TextInput(
        #                attrs = {
        #                'class': 'classe-a classe-b',
        #                'placeholder': 'Escreva aqui (veio do init)',
        #                }
        #),
        #        label = 'Primeiro nome',
        #        help_text= 'Texto de ajuda para seu usuário.',
        #)
# Quando eu passo um texto para o 'help_text' eu tenho que renderizar esse texto no 'create.html'
# Usando as classes de 'help_text' que já estão prontas no arquivo de css.
# Somente depois de renderizar é que o texto que está no 'help_text' vai aparecer
# Eu posso colocar 'help_text' em qualquer campo que eu quiser do meu input. Ele é mto utilizado
        #qualquer = forms.CharField(
        #        widget = forms.TextInput(
        #            attrs = {
        #                'class': 'classe-a classe-b',
        #                'placeholder': 'Escreva aqui (veio do init)',
        #            }
        #        ),
                #label = 'Primeiro nome', 
                # Se eu tirar o 'label' ele vai usar como 'rótulo' o próprio nome do campo
        #        help_text= 'Texto de ajuda para seu usuário.',
    #)
# Eu posso tbm criar um novo campo a partir daqui (um campo que não esteja no 'model')
# Apesar de isso não ser mto utilizado
# O campo 'qualquer' não está no 'model', ele é somente do 'forms'. Foi feito somente como exemplo.
        #def __init__(self, *args, **kwargs): NÃO ESTÁ SENDO USADO POR ISSO COMENTEI O 'INIT'
# Agora jogo tudo pra dentro do 'init' da super classe
        #        super().__init__(*args, **kwargs)
# Vou pegar os campos que eu tenho aqui dentro
# Vem um dicionário em que a chave desse dicionário será o campo
# Dessa forma eu faço a mesma coisa sem precisar criar um novo 'widget'
# 'attrs' será um dicionário, posso chamar um método do dicionário '.update()'
# Dessa forma eu vou ter exatamente a mesma coisa 
# Dessa forma eu estou atualizando o 'widget' que já estava no campo
# Não precisei criar um novo 'widget' pro campo
        #self.fields['first_name'].widget.attrs.update({
        #        'class': 'classe-a classe-b',
        #        'placeholder': 'Escreva aqui (veio do init)',
        #})
    
# Aqui dentro temos que indicar qual o meu model e depois tbm temos que indicar quais campos
# Desse model eu quero no meu formulário
        class Meta: # Vamos criar aqui uma 'MetaClass' que vai receber configurações relacionadas com o meu form
                model = models.Contact # Informo qual o model que vai servir de base (lembrando que o model é a base de dados)
# Agora vamos colocar uma tupla com os campos desse model que eu quero no meu form
# Não esquecer de deixar uma ',' no final mesmo que eu passe somente 1 campo
# Os campos vem como str
                fields = ('first_name', 'last_name', 'phone',
                          'email', 'description', 'category',
                          'picture',)
# Agora preciso passar esse formulário pro 'context' pra ele ir pra dentro do 'template'

# Podemos mudar o 'widget' de um campo específico do meu formulário:
# É usado quando eu quero mudar algo que está configurado como padrão
# É o que está DENTRO do campo que será 'renderizado' no html
        #widgets = {
            # Dessa forma quando eu digito o 'first_name' fica aparecendo aquelas bolinhas como se fosse password
            #'first_name': forms.PasswordInput()
        #    'first_name': forms.TextInput(attrs = {'class': 'classe-a classe-b',
        #                                           'placeholder': 'Escreva aqui',})
# Esse 'attrs' é relacionado aos ATRIBUTOS do 'widget' (alguns podem ser configurados conforme eu quero)
# São atributos html dentro do meu 'input' desse campo específico 'first_name'
# Dessa forma que foi feita acima estou criando um novo 'widget' pra esse input específico
# Mas existem outras formas de mexer com widgets
# Seria eu acessar o 'init' dessa classe acima
        #}

# Vou sobrescrever um método chamado '.clean' que vai tratar dos erros no formulário:
# Esse método será chamado antes de salvar os dados na base de dados. Se aparecer algum erro não irá para a base de dados
# Esse método tem acesso a todos os campos do meu formulário
# Mto utilizado quando eu estiver validando um campo que dependa de outro campo
# Ou quando estiver validando algo que não esteja relacionado com o campo em si mas com o formulário inteiro
        def clean(self):
                cleaned_data = self.cleaned_data # Tenho acesso aos dados limpos do meu formulário salvos em um dicionário
                first_name = cleaned_data.get('first_name')
                last_name = cleaned_data.get('last_name')

                if first_name == last_name:
                        msg = ValidationError(
                                        ' O primeiro nome não pode ser igual ao segundo nome.',
                                        code = 'invalid'
                                        )
                        self.add_error('first_name', msg)
                        self.add_error('last_name', msg)
# Dessa forma acima se o usuário deigitar alguma coisa igual nos 2 valores vai gerar erro
# É quase como se fosse 'password' e 'confirmação de password'

        #print(cleaned_data)
# É tbm do '.ModelForm' o '.add_error' e serve pra eu adicionar/simular um erro no campo que eu quero
# Sem nenhum 'if' pra validar nada
# Eu posso ter mais de um erro 'errorlist'
                #self.add_error(
                #'first_name',
            #None, (só se for trabalhar com '.non_field_errors')
                #ValidationError('Mensagem de erro', code= 'invalid'))
# Criação de mais um erro: 
# Se eu colocar 'None' nesse primeiro parâmetro fica como '.non_field_errors'
                #self.add_error(
                #'first_name',
            #None, (só se for trabalhar com '.non_field_errors')
                #ValidationError('Mensagem de erro 2', code= 'invalid')
        #)
# Existe uma outra forma de fazer isso, por isso comentei as anteriores: 
                return super().clean()
# Por exemplo, para validar o campo 'first_name':
# É um outro método
# Lembrando que auqi eu já estou trabalhando no campo em si
        def clean_first_name(self):
                first_name = self.cleaned_data.get('first_name')
                #print('Passei no clean do first_name.') # Isso vai aparecer no meu terminal
# Agora vamos fazer aqui um exemplo de validação: Não salva na base de dados
                if first_name == 'ABC':
                        self.add_error(
                                'first_name',
                                ValidationError('Veio do add_error', code= 'invalid')
                        )
                        #raise ValidationError(
                        #        'Não digite ABC neste campo.',
                        #        code= 'invalid'
                        #        )
# Essa forma valida 1 campo específico
# A diferença entre 'raise' e 'add_error' é que 'rase' para a execução do código
# Se eu tivesse mais erros pra baixo o codigo estaria parado alí no erro de cima
# Nada que vem depois do 'raise' é executado
# Às vezes é melhor usar o 'add_error'
# Se eu quiser eu posso mudar o valor que eu retorno aqui embaixo
# Aqui embaixo eu retorno o valor que passou (se passou o valor quer dizer que está correto)
                return first_name

# AGORA VAMOS CRIAR UM OWNER:
# Para isso vamos usar o módulo 'UserCreationForm' que importamos
class RegisterForm(UserCreationForm):
# Uma forma de obrigar que alguns campos sejam preenchidos 'required=True':
        first_name = forms.CharField(
                required=True,
                min_length=3, # Tamanho mínimo
                #error_messages= {
                #        'required': 'Erro bla bla' # Posso mudar as mensagens de erro se eu quiser
                #}
        )
        last_name = forms.CharField(
                required=True,
                min_length=3, )
        email = forms.EmailField()
        
# A partir do momento em que eu criar a classe Meta aqui dentro eu tenho que eu mesmo informar as coisas importantes
# Uma das coisas que precisamos informar pra essa classe Meta é qual o 'Model' User
# Para isso importamos o model User padrão do django
# Depois disso precisamos informar os 'fields' (uma tupla onde eu passo quais campos eu quero)
# Nos 'fields' temos 2 passwords, pq 1 é a senha e o outro é a confirmação de senha
        class Meta:
                model = User
                fields = (
                        'first_name', 'last_name', 'email',
                        'username', 'password1', 'password2',
                )
# Vamos não permitir que existam 2 emails iguais para usuários diferentes:
        def clean_email(self):
                email = self.cleaned_data.get('email') # Para pegar o email
# Aqui no meio disso eu posso fazer a validação de email. (User = model)
                if User.objects.filter(email=email).exists(): # Esse 'exists()' retorna boolean
                        self.add_error(
                                'email',
                                ValidationError('Já existe este e-mail.', code='invalid')
                        )
                return email

# VAMOS CRIAR UM OUTRO FORMULÁRIO:
class RegisterUpdateForm(forms.ModelForm): # Da mesma forma que fizemos lá no 'Contact'
# Aqui vamos trabalhar em praticamente todos os campos: colocando alguns limites e algumas obrigações
        first_name = forms.CharField(
        min_length=2,
        max_length=30,
        required=True,
        help_text='Required.',
        error_messages={
            'min_length': 'Please, add more than 2 letters.'
        }
    )
        last_name = forms.CharField(
        min_length=2,
        max_length=30,
        required=True,
        help_text='Required.'
    )
# Para esse campo vamos precisar importar esse 'password_validation':
# Vai aparecer todo aquele texto de validação de password que fica embaixo do campo de password
        password1 = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        help_text=password_validation.password_validators_help_text_html(),
        required=False,
    )

        password2 = forms.CharField(
        label="Password 2",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        help_text='Use the same password as before.',
        required=False,
    )
        class Meta:
                model = User
                fields = (
                        'first_name', 'last_name', 'email',
                        'username',
                )

# Vamos definir um método para salvar as novas senhas:
        def save(self, commit=True): # O commit por padrão é mesmo 'True'
                cleaned_data = self.cleaned_data
                user = super().save(commit=False) # Tenho os dados do usuario sem commitar essas alterações do meu formulário
                password = cleaned_data.get('password1')

                if password: # Se tem algum dado nessa variável 'password' acima
                        user.set_password(password)

                if commit:
                        user.save()
# Aqui eu tenho sempre que retornar o usuário de volta: importante pq pode ser preciso pegá-lo na view
                return user


# Vamos definir o método 'clean': para dizer se as duas senhas são as mesmas
        def clean(self):
                password1 = self.cleaned_data.get('password1')
                password2 = self.cleaned_data.get('password2')

                if password1 or password2: # Se qualquer um dos 2 campos forem enviados
                        if password1 != password2: # Será checado se os 2 são diferentes
# Se forem diferentes será enviado um erro
                                self.add_error(
                                        'password2',
                                        ValidationError('As senhas não batem')
                                )
                return super().clean()
# Lembrando que no 'user' não existe 'password1' nem 'password2'
# Vamos precisar fazer uma checagem diferente para o 'email'
# Dessa forma está dizendo que o email já existe, mas é o meu próprio email (que não será editado)
        def clean_email(self):
                email = self.cleaned_data.get('email')
                current_email = self.instance.email # Esse é o meu email atual

                if current_email != email: # Quer dizer que o usuário quer alterar o seu email
# Porque o email que está na base de dados é diferente do email que ela está reenviando
                        if User.objects.filter(email=email).exists(): # Esse 'exists()' retorna boolean
                                self.add_error(
                                'email',
                                ValidationError('Já existe este e-mail.', code='invalid')
                        )
                return email

        def clean_password1(self): # Vamos validar o password usando o 'password1'
                password1 = self.cleaned_data.get('password1')
# Se a pessoa não mandar nada nesse 'password1' quer dizer que ela não quer atualizar a senha
# E não é pra fazer nada
                if password1:
                        try:
                                password_validation.validate_password(password1)
                        except ValidationError as errors: # Se tem algum erro aqui eu tenho que passar esse erro pra dentro da minha classe
                                self.add_error(
                                        'password1',
                                        ValidationError(errors)
                                        )

                return password1

                