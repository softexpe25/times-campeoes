🏆 Código Python POO para Gestão de Campeões

O código simula a gestão de uma lista de campeões de futebol.Utiliza classes, objetos e métodos que serão manipulados, diretamente no seu terminal, pelos protocolos HTTP (GET, POST, PUT e DELETE). Ele conta com dados pré-carregados dos times campeões nos últimos 10 anos da Libertadores e da Liga dos Campeões. implementa duas classes: a classe {Campeonato} funciona como um repositório de dados (uma espécie de banco de dados simples) e implementa os métodos de gestão elencados acima. O dicionário self.campeoes armazena os objetos (Campeão), usando o ano. Atua para gerenciar os campeões.
A classe {Campeão} modela a informação de um único título. Cada objeto dessa classe contém ano, time e campeonato para associar  a cada título.


📝 GET(consulta/leitura direto no navegador)
No navegador adicionar para visualizar tudo: http://127.0.0.1:5000/libertadores/
ou para visualizar cada elemento da libertadores por exemplo http://127.0.0.1:5000/libertadores/2024 (2025, 2026, 2018...)

# A partir dos proximos métodos, após implementá-los usar o GET ou atualizar o navegador para verificar se deu certo 

## Esses metodos abaixo, serão implementados no terminal e não no navegador

✅ POST(cria elementos)
No terminal, adicionar a linha de comando abaixo para inserir o Flamengo,
se caso for o campeão da libertadores de 2025:
Invoke-WebRequest -Uri http://127.0.0.1:5000/libertadores/ -Method POST -Headers @{"Content-Type" = "application/json"} -Body '{"ano": 2026, "time": "Flamengo (BRA)"}'

🔄 PUT(Atualizar)
No terminal, adicionar a linha de comando abaixo para atualizar caso o palmeiras seja o campeão da libertadores em 2025:
Invoke-WebRequest -Uri http://127.0.0.1:5000/libertadores/2024 -Method PUT -Headers @{"Content-Type" = "application/json"} -Body '{"time": "Fluminense (BRA)"}'

🗑️ DELETE(Remover)
No terminal, adicionar a linha de comando abaixo para deletar ou flamengo se ele não for o campeão da libertadores de 2025:
Invoke-WebRequest -Uri http://127.0.0.1:5000/libertadores/2015 -Method DELETE


🚨 Para executar as Requisições
no vscode, usa-se duas janelas de terminal:
1- primeira janela
Abrir a pasta no terminal com o arquivo usando: app.py,
Executar o servidor Flask com o seguinte comando: python app.py,

2 - segunda janela:
com servidor Flask rodando (executando python app.py em um terminal) na outra janela, copiar e colar os comandos que desejar usar(POST, PUT ou DELETE) conforme os comandos acima acima. Depois disso, verificar se a alteração funcionou usando o GET no navegador(o comando teambém esta acima)
