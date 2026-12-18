from django.core.exceptions import ValidationError
from django import forms
from . import models
# VAMOS CRIAR UM FORMULÁRIO AQUI E DEPOIS MOVÊ-LO PARA OUTRO ARQUIVO:
# Para criar um formulário eu crio a minha própria classe:
# Não precisamos criar um form dozero aqui pq já temos os campos lá do model
# Então vamos criar um form baseado no model
class ContactForm(forms.ModelForm):
# Aqui dentro temos que indicar qual o meu model e depois tbm temos que indicar quais campos
# Desse model eu quero no meu formulário
    class Meta: # Vamos criar aqui uma 'MetaClass' que vai receber configurações relacionadas com o meu form
        model = models.Contact # Informo qual o model que vai servir de base (lembrando que o model é a base de dados)
# Agora vamos colocar uma tupla com os campos desse model que eu quero no meu form
# Não esquecer de deixar uma ',' no final mesmo que eu passe somente 1 campo
# Os campos vem como str
        fields = ('first_name', 'last_name', 'phone',)
# Agora preciso passar esse formulário pro 'context' pra ele ir pra dentro do 'template'

# Vou sobrescrever um método chamado '.clean' que vai tratar dos erros no formulário:
# Esse método será chamado antes de salvar os dados na base de dados
    def clean(self):
        #cleaned_data = self.cleaned_data # Tenho acesso aos dados limpos do meu formulário salvos em um dicionário
        #print(cleaned_data)
# É tbm do '.ModelForm' o '.add_error' e serve pra eu adicionar/simular um erro no campo que eu quero
# Sem nenhum 'if' pra validar nada
# Eu posso ter mais de um erro 'errorlist'
        self.add_error(
            'first_name',
            #None, (só se for trabalhar com '.non_field_errors')
            ValidationError('Mensagem de erro', code= 'invalid')
        )
# Criação de mais um erro: 
# Se eu colocar 'None' nesse primeiro parâmetro fica como '.non_field_errors'
        self.add_error(
            'first_name',
            #None, (só se for trabalhar com '.non_field_errors')
            ValidationError('Mensagem de erro 2', code= 'invalid')
        ) 
        return super().clean()