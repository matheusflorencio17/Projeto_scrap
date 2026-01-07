Este projeto realiza a coleta automatizada de notícias utilizando duas abordagens: consumo de API pública e Web Scraping. Para que o projeto funcione corretamente, siga rigorosamente os passos abaixo.

- Requisitos básicos
    É necessário ter o Python versão 3.10 ou superior instalado no computador. Também é necessário possuir acesso à internet durante a execução do projeto. O sistema operacional Windows é o ambiente de referência para este projeto.

- Obtenção da API Key
    O projeto utiliza a NewsAPI para coleta de notícias via API. Para obter a chave de acesso, acesse o site oficial da NewsAPI (https://newsapi.org),
    crie uma conta gratuita e gere sua API Key. Guarde essa chave, pois ela será utilizada na configuração do projeto.

- Clonagem ou obtenção do projeto
    Faça o download ou clone o repositório do projeto para um diretório local de sua preferência. Após isso, acesse a pasta raiz do projeto utilizando o terminal ou prompt de comando.

- Criação do ambiente virtual (opcional, porém recomendado)
    Crie um ambiente virtual para isolamento das dependências do projeto executando o comando python -m venv venv. Ative o ambiente virtual conforme o sistema operacional. No Windows, utilize venv\Scripts\activate.

- Instalação das dependências
    Com o ambiente virtual ativo, instale todas as dependências necessárias executando o comando pip install -r requirements.txt. Aguarde a finalização do processo antes de prosseguir.

- Configuração das variáveis de ambiente
    Na raiz do projeto, possui um arquivo chamado .env. Dentro desse arquivo, configure as seguintes variáveis de ambiente:

        CHROMEDRIVER_PATH="PREENCHA COM O CAMINHO DO SEU CHROMEDRIVER AQUI"
        NEWS_API_KEY="PREENCHA COM A SUA CHAVE DA NEWS API AQUI"

    Essas variáveis são obrigatórias para o correto funcionamento da coleta via API e via Selenium.

- Configuração do ChromeDriver
    O projeto utiliza Selenium para execução do modo visual de Web Scraping. Para isso, é necessário copiar a pasta do ChromeDriver fornecida no projeto para o diretório C:\ Certifique-se de que o executável esteja disponível no caminho C:\ChromeDriver\chromedriver.exe. O Chrome instalado na máquina deve ser compatível com a versão do ChromeDriver utilizada.

- Execução do projeto
    Após concluir todos os passos anteriores, o projeto pode ser executado de duas formas, de acordo com o tipo de coleta desejada:
        Para executar a coleta de notícias via API (NewsAPI), utilize o comando abaixo a partir da raiz do projeto:
            python src/main_api.py
        Essa execução realizará a coleta de notícias por meio da API pública configurada no arquivo .env, gerando um arquivo CSV com os dados retornados.

        Para executar a coleta de notícias via Web Scraping, utilize o comando:
            python src/main_scraping.py
        Essa execução realizará a coleta diretamente do site configurado (G1), podendo operar em modo background (BeautifulSoup) ou modo visual (Selenium), conforme a configuração do código e das variáveis de ambiente.

- Resultado da execução
    Ao final da execução, será gerado um arquivo CSV no diretório configurado pelo projeto. O nome do arquivo conterá a data e o horário da coleta, permitindo rastreabilidade das execuções. O arquivo CSV conterá informações como fonte da notícia, título, URL e data/hora da coleta.