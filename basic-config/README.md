Automação de switches Cisco IOS
O script usa Python 3 e Netmiko para aplicar os comandos de basic_config.txt via SSH em todos os switches da lista all_devices, um por vez.
Instalação
No Ubuntu, instale o Python 3, o pip e o Netmiko.
sudo apt update
sudo apt install python3 python3-pip
python3 -m pip install --user netmiko
Como usar
1. Ajuste os IPs dos switches em script-basic-config.py.
2. Na mesma pasta, crie ou edite basic_config.txt com um comando do Cisco IOS por linha.
3. Abra o terminal nessa pasta e execute o script.
   python3 script-basic-config.py
4. Quando solicitado, informe o usuário e a senha de uma conta com acesso SSH e permissão para configurar todos os switches.
