from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# id (primary key - automático). Lembrando que é usado para buscar valores na base de dados
# first_name (string), last_name (string), phone (string)
# email (email), created_date (date), description (text)
# category (foreign key), show (boolean), owner (foreign key)
# picture (imagem)

# O que tem campo específico utilizamos o campo específico
# O que não tem campo específico colocamos 'string'
# O que está entre () são os campos que serão utilizados
# string é limitado, até 255 caracteres no máximo
# Se eu precisar de uma coisa maior do que 255 caracteres eu utilizo um campo de 'text'
# Isso é algo forçado pelo próprio programa

# 'category' será outro 'model', ou seja, outra tabela na base de dados.
# É como se o contado dependesse dessa categoria existir

# 'owner' será o dono do contato, quem criou o contato na tabela

# Vamos criar aqui uma nova classe (NOVO 'MODEL'):
# Lembrando que o 'id' vem automaticamente pelo Django (será, como sempre, a PK dessa tabela). Única coisa que não convém alterar
class Category(models.Model):
    class Meta: # Aqui vamos fazer uma 'configuração dos meus dados' para corrigir alguns erros que acontecem de forma automática
        verbose_name = 'Category' # Sempre que eu buscar pelo singular desse nome
        verbose_name_plural = 'Categories' # Sempre onde tem que ser plural vai aparecer o que está aqui
# Aqui dentro vou colocar os campos que eu quero na categoria
    name = models.CharField(max_length= 50)

    def __str__(self): # Lembrar de deixar isso definido aqui tbm
        return self.name # Retornando o único campo que eu vou ter nessa tabela
# Como eu defini isso depois tenho que fazer de novo as 'makemigrations' e 'migrate' pra garantir que nada ficou pra trás

# Para criar um model eu crio uma classe:
# O nome dessa classe (da coisa que vou criar) tem que vir no singular
# Essa classe vai herdar do módulo que foi importado (models.Model)
# Essa será nossa tabela, que será utilizada para fazer o CRUD
# Vamos ter que migrar essa model para gerar a tebela na base de dados
# Quando crio uma tabela na base de dados um campo que é primordial é o 'ID'
# Esse id é gerado automaticamente pelo Django
class Contact(models.Model): # Criação da tabela
# Agora preciso criar um campo pra essa tabela. Utilizo 'model.field alguma coisa'
# 'first_name' será o nome do campo
# No campo do django 'string = CharField'. Tudo o que for string pode ser configurado dessa mesma forma com o mesmo tamanho
    first_name = models.CharField(max_length= 50,) #verbose_name= 'Primeiro')
    last_name = models.CharField(max_length= 50, blank= True)
    phone = models.CharField(max_length= 50) #, verbose_name= 'Telefone')
    email = models.EmailField(max_length= 254, blank= True) # 'blank= True' se eu quiser colocar o campo como opcional
# Todos esses campos (de texto) que estão sendo criados dessa maneira são por padrão obrigatórios 
# Eu não conseguiria registrar uma pessoa sem algum desses campos
# 'created_date' é a data em que o contato foi criado. Esse campo não deve ser editado pelo utilizador
# Esse campo tem que ser preenchido automaticamente
    created_date = models.DateTimeField(default= timezone.now) # Essa função não é executada aqui
# É o django que vai executar essa função no momento em que o contato for registrado
    description = models.TextField(blank= True) # Aqui eu não preciso passar nada de limitação de tamanho caso eu não queira
# Agora vamos criar o campo 'show' na tabela:
    show = models.BooleanField(default= True)
# Adicionar o campo 'picture':
    picture = models.ImageField(blank= True, upload_to= 'pictures/%Y/%m/') 
# Não é recomendável ser forçado a enviar uma imagem sempre que eu for criar algo (blank= True)
# 'upload_to' preciso informar pra onde eu quero que vá a imagem que for enviada
# Nesse caso essa pasta 'pictures' será criada dentro da pasta 'media' que definimos no 'settings.py'
# Dentro da pasta 'pictures' ele vai criar uma pasta do ano atual e dentro dessa pasta do ano atual 
# Ele vai criar uma pasta do mês atual (fica uma pasta dentro da outra mesmo)
# Pode ocorrer algum problema se eu forçar que os usuários mandem algo sendo que já existe algum contato cadastrado lá

# Se eu colocar a 'category' aqui como se fosse os outros campos acima e não como uma foreign key
# Todos os contatos terão esse mesmo campo e se eu fosse mexer em alguma categoria eu teria que passar em todos os contatos
# Para garantir consistência nos meus dados é melhor que alguns campos como o da category não fique aqui como uma 'str' (como os outros acima)
# Então é melhor gerar outro model que tbm vai ter a sua tabela na base de dados, vai ter a sua 'PK' e tbm vai ter os campos necessários
# Para uma tabela de categorias
# Isso me permite, quando for registrar um contato, buscar o 'id' da categoria que eu quero pra aquele contato e adicionar aqui
    category = models.ForeignKey(Category, on_delete= models.SET_NULL, blank= True, null= True)
# Sendo assim, essa tabela 'contact'vai depender da tabela de 'category'
# Mas eu tbm posso fazer de uma forma em que permita que isso fique nulo no contato (pra depender menos um pouco)
# 'on_delete' eu informo pra base de dados o que eu faço quando eu deletar essa 'Category' que está linkado nesse contato
# 'CASCADE' esse modo informa que a categoria específica será deletada JUNTAMENTE com todos os contatos que tem essa category (é perigoso)
# 'SET_NULL' significa que quando eu deletar uma categoria, lá nos contatos que usam essa categoria esse campo ser configurado para 'nulo'

# Adicionar o novo campo 'owner' na tabela 'Contacts':
# Para isso tivemos que importar o módulo lá em cima
# Lembrando que assim como 'category' aqui tbm teremos uma 'foreignkey'
    owner = models.ForeignKey(User, on_delete= models.SET_NULL, blank= True, null= True)


# Qualquer coisa que eu mudar no meu model tenho que executar o comando: 'python manage.py makemigrations'
# O django tem que ver o que eu alterei no meu model e se precisar gerar uma migração pra depois aplicar essa migração
# O código para aplicar essa migração: 'python manage.py migrate'
# Aplicar significa salvar tudo isso na minha base de dados

# Esse método será escrito pra que seja sobrescrito com o que for preciso
# O que for escrito aqui vai aparecer em todos os contatos que eu adicionar 
    #def __str__(self):
    #    return 'Qualquer coisa'
# Por isso é melhor escrever algo que seja mais fácil de identificar cada contato

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

# Isso é importante eu tenho que fazer essa configuração 
# Mas não é isso que eu quero na minha área administrativa
# Essa configuração que eu quero tem que ser feita lá no arquivo 'admin.py'
