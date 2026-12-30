# flake8: noqa (caso sinalize que eu tenha algo aqui nesse arquivo que não esteja usando)
# type: ignore (caso ocorra algum erro de tipagem)
# Não convém desativar essas coisas dentro dos arquivos que são a parte mais importante (onde tem as lógicas)

from .contact_views import *
from .contact_forms import *
from .user_forms import *


# Quando eu importo esse 'pachage' esse '__init__' será a primeira coisa a ser executada
# Tudo o que eu fizer aqui será executado primeiro do que o que está nos outros arquivos
# Dessa forma eu estou 'enganando' o django.
# Sempre que eu criar um novo arquivo com uma nova 'view' dentro 
# Eu tenho que vir aqui nesse '__init__' e importar TUDO o que está dentro desse novo arquivo com essa nova 'view' 

# Como estmaos importanto TUDO de um módulo, temos que ter cuidado com os nomes
# Não podemos ter o mesmo nome de 'views', por exemplo, em módulos diferentes (sempre conferir isso)