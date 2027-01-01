# Automação de switches Cisco IOS

O script utiliza **Python 3** e **Netmiko** para aplicar os comandos do arquivo `basic_config.txt` via SSH em múltiplos switches Cisco, de forma sequencial.

## 📦 Instalação

No Ubuntu, instale o Python 3, o pip e o Netmiko.

```bash
sudo apt update
sudo apt install python3 python3-pip
python3 -m pip install --user netmiko
```

## 🚀 Como usar

1. Ajuste os endereços IP dos switches no arquivo `script-basic-config.py`.

2. Na mesma pasta, crie ou edite o arquivo `basic_config.txt` com os comandos Cisco IOS que deseja aplicar, um por linha.

3. Abra o terminal na pasta do projeto e execute o script.

```bash
python3 script-basic-config.py
```

4. Quando solicitado, informe o usuário e a senha de uma conta com acesso SSH e permissão para configurar os switches.
