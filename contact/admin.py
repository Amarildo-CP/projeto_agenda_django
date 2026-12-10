from django.contrib import admin
from contact import models


# Podemos usar um decorator pra finalmente registrar:
@admin.register(models.Contact) # Tenho que importar esse módulo para usá-lo aqui
# Existem algumas formas de fazer o registro desse model na admin do django
# A forma mais interessante é criando uma classe com o mesmo nome do model + admin
class ContactAdmin(admin.ModelAdmin): # Herdo do que foi importado lá em cima
# Aqui posso aproveitar pra fazer algumas configurações importante pra minha área admin:
# Nessa variável 'list_display' eu informo quais campos eu quero colocar lá no display (permite ordenar os contatos de várias formas)
# Geralmente aqui trabalhamos com tuplas (se for sem os parênteses tem que lembrar de colocar uma vírgula no final)
# Algumas configurações podem depender de outras (por isso pode aparecer alguns erros aqui)
    list_display = 'id', 'first_name', 'last_name', 'phone', 'show',
# Esse 'ordering' já manda ordenado, não preciso ordenar lá na página da admin (pode ser preciso fazer assim)
# Sem nada ele vai adotar a config 'crescente', pra ser decrescente tem que colocar um '-'
    ordering = '-id',
# Tbm podemos criar filtros:
# Posso fazer filtros no período de tempo que eu quero
# Como ainda não temos contatos suficientes não vai fazer mta diferença
# Por isso vou comentar essa linha de código
    #list_filter = 'created_date', 
# Tbm podemos colocar um 'search_fields' para pesquisar contatos específicos: isso adiciona um campo de pesquisa na página
# Eu informo por quais campos eu quero fazer a busca
    search_fields = 'id', 'first_name', 'last_name',
    list_per_page = 10
# 'list_per_page' vai mostrar o número de valores por página que eu estabelecer aqui
# Ele vai montar uma paginação no canto inferior esquerdo da página
    list_max_show_all = 200 # Quando eu seleciono 'mostrar tudo' não vai mostrar mais do que o valor que eu estabelecer aqui
    list_editable = 'first_name', 'last_name', 'show',
# 'list_editable' eu posso informar quais campos vou permitir que sejam editáveis no próprio display
# Sem ter que abrir o contato
    list_display_links = 'id', 'phone', #'first_name'
# 'list_display_links' vai permitir que eu coloque links nos campos que eu definir
# Isso pode gerar um erro pq o valor de 'first_name' não pode estar nesses 2 últimos lugares ao mesmo tempo
# O servidor nem vai mais atualizar. Por isso comentei o 'first_name'

# Só de fazer assim o model já aparece lá na admin (já no plural mas as vezes falha - tem que configurar)
# Quando eu clico e abro esse model na admin aparece (adicionar contact)
# O Django pega tudo tendo como base o nome do model 
# Quando eu clico em adicionar contact aparece um formulário pronto pra ser preenchido
# O django já deixa mta coisa preparada pra ser usada 
# Tudo o que está em negrito quer dizer que é campo obrigatório (não tem o 'blank = True')
# Se eu alterar esse 'blank' não será preciso de fazer uma migração pq ele trabalha na área do model
# Ou seja, nos formulários do django e não na base de dados em si
# Existem outros comandos que trabalham na base de dados aí sim será preciso fazer migrações 
# Pra ser atualizado
# Depois que eu adiciono e salvo no canto superior esquerdo aparece um número entre ()
# Esse numero é o 'id' do contato que foi atribuido automaticamente

# No caso do email, como foi escolhido um campo de email mesmo se eu colocar um email invalido ele 
# Vai acusar e mostrar mensagem, não deixa avançar (não precisamos fazer validação de nada)

# VAMOS REGISTRAR A OUTRA TABELA: 'Category'
# Ao registrar nós criamos uma nova tabela
@admin.register(models.Category) # Lembrando que esse módulo 'models' já foi importado lá em cima
class CategoryAdmin(admin.ModelAdmin):
    list_display = 'name', # Aqui eu defino os campos que eu quero pra essa nova tabela
    ordering = '-id',
    