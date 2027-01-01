Automação de switches Cisco IOS com Python 3 e Netmiko

O script script-basic-config.py lê os comandos de basic_config.txt e os envia via SSH a cada switch da lista all_devices, um por vez. Para mudar os comandos, basta editar o arquivo de texto.
[!WARNING]

O script aplica a mesma configuração a todos os switches, sem pedir confirmação. Teste primeiro em um equipamento de laboratório. O script exibe o conteúdo do arquivo e a saída do IOS no terminal. Mantenha senhas e outros segredos fora do arquivo e do repositório.
