# TCC
Repositorio criado para uso do TCC
1. Preparação do AmbienteCertifique-se de que você tem o Docker instalado. Na pasta do projeto que criamos:Crie a pasta de logs para o Docker conseguir escrever: mkdir logsSuba o Honeypot:Bashdocker-compose up -d


Instale as dependências Python no seu ambiente local:Bashpip install pandas scikit-learn
2. Executando o "Cérebro"Abra um terminal e execute o arquivo principal. Ele ficará em modo "espera", aguardando os ataques:Bashpython main.py


3. Como Testar (Simulando o Ataque)Agora vem a parte divertida. Abra um segundo terminal (este será o terminal do "hacker"). Vamos tentar conectar no Honeypot que está rodando na porta 2222.Teste A: O Bot Comum (Padrão)A maioria dos bots tenta senhas simples repetidamente.Bashssh root@localhost -p 2222
# Quando pedir a senha, digite "123456" ou "admin"
Repita isso umas 5 ou 10 vezes. A IA vai entender que esse é o "comportamento padrão" de ruído da internet.Teste B: A Anomalia (O Alvo da IA)Para testar se a IA detecta algo estranho, mude drasticamente o comportamento. Tente um usuário muito longo ou uma senha extremamente complexa que foge do padrão que você usou antes.Bashssh usuario_muito_especifico_xpto_99@localhost -p 2222
# Digite uma senha aleatória de 50 caracteres


4. O que observar no LogNo terminal onde o main.py está rodando, você verá a saída em tempo real:EventoSaída EsperadaPrimeiros 50 ataques`[Coletando dados...] IP: 127.0.0.1Após o treino (Bot)`[Ataque Comum (Bot)] IP: 127.0.0.1Ataque Diferente`[⚠️ ANOMALIA] IP: 127.0.0.15. 


Dicas para um Teste RealistaSe você quiser ver ataques de verdade (não apenas os seus):

Port Forwarding: No seu roteador, aponte a porta externa 22 para a porta 2222 do seu PC (Cuidado: faça isso apenas se souber isolar bem sua rede, como você viu nos seus estudos de redes e DNS).

Cloud: Suba esse projeto em uma VPS barata (DigitalOcean ou AWS). Em menos de 10 minutos, robôs da internet inteira começarão a bater na sua porta e a IA começará a trabalhar sozinha.

Nota de Segurança: Como você está mexendo com segurança e hardware (Arduino/Eletrônica), lembre-se que o Honeypot deve estar sempre em uma Rede Isolada (DMZ) ou em um container para evitar que um atacante real "escape" para sua máquina principal.


Como criar DMZ:
1. DMZ via Roteador Doméstico (O mais simples)
A maioria dos roteadores tem uma função chamada "DMZ Host".

Como funciona: Você define um IP fixo para o computador que rodará o Honeypot (ex: 192.168.1.50).

Configuração: No painel do roteador, você aponta a DMZ para esse IP. Isso expõe todas as portas desse PC diretamente para a internet.

Risco: É o método menos seguro, pois se o PC for comprometido, ele ainda está fisicamente na mesma rede que os outros.

2. DMZ com "Roteador em Cascata" (Segurança Física)
Se você tiver um roteador velho sobrando (já que você gosta de eletrônica e hardware, talvez tenha um):

Conecte o Roteador A (Principal) à Internet.

Conecte o Roteador B (Honeypot) em uma porta LAN do Roteador A.

O Honeypot fica no Roteador B.

Resultado: O Roteador A cria uma barreira natural (NAT) que impede o Roteador B de "enxergar" quem está conectado no A, mas o B continua acessando a internet.

3. DMZ Virtual via Cloud (O mais recomendado)
Dada a sua experiência com Python e redes, esta é a opção mais barata (muitas vezes gratuita) e profissional:

Crie uma conta na AWS (EC2) ou Google Cloud.

Suba uma instância Linux (Ubuntu) no nível gratuito.

Configure o Security Group (o firewall da nuvem) para liberar apenas as portas do Honeypot (2222, 80, etc.).

Vantagem: O ataque acontece nos servidores da Amazon/Google. Sua rede doméstica fica 100% invisível e segura.

Implementação Técnica: Isolamento via Docker Network
Independentemente de onde você rodar, você deve isolar o container dentro do próprio PC usando uma rede bridge customizada no Docker:

No seu docker-compose.yml, adicione:

YAML
networks:
  honeypot_net:
    driver: bridge
    internal: false # Permite acesso à internet, mas isola de outros containers

services:
  cowrie:
    image: cowrie/cowrie:latest
    networks:
      - honeypot_net
    # ... resto das configs



Configurar Firewall na nuvem:
1. Criando a "Rede de Captura" (Security Group)Imagine o Security Group como uma recepção de prédio: ninguém entra a menos que esteja na lista. Para o seu Honeypot funcionar, você precisa configurar duas regras de entrada (Inbound Rules):PortaProtocoloOrigemMotivo22TCPSeu IP (Meu IP)Para você acessar o servidor via SSH e mexer no código.2222TCPQualquer lugar (0.0.0.0/0)Para os atacantes caírem no Honeypot Cowrie.2. Configurando o Servidor (O "Honeypot Host")Ao criar sua instância (Ubuntu 22.04 LTS é o ideal):Instale o Docker: Siga o processo padrão (apt install docker.io).Suba o Projeto: Clone seu repositório ou copie os arquivos que estruturamos antes.Mapeamento de Portas: No docker-compose.yml, certifique-se de que a porta externa está correta:YAMLports:
  - "2222:2222" # A porta do mundo real (2222) vai para o container
3. O Truque da "Porta 22"Se você quer que seu Honeypot pareça um servidor SSH real, você pode fazer um redirecionamento interno no Linux. Atacantes raramente procuram a porta 2222; eles atacam a porta 22.Para fazer isso sem perder o acesso ao seu próprio servidor, você deve:Mudar o SSH real do seu servidor para a porta 4321 (ou outra de sua escolha).Configurar o Docker para ouvir na porta 22.4. Como monitorar o progressoUma vez que o servidor estiver no ar na nuvem, o fluxo de dados será muito maior. Para não precisar ficar logado no terminal o tempo todo, podemos adicionar um WebHook simples no seu arquivo alerts.py (dentro da pasta src/ que criamos):Pythonimport requests

def send_telegram_alert(message):
    token = "SEU_TOKEN_AQUI"
    chat_id = "SEU_CHAT_ID"
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={message}"
    requests.get(url)
Dessa forma, toda vez que a IA detectar uma Anomalia, você recebe uma notificação no celular em tempo real, esteja onde estiver.