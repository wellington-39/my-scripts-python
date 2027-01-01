# Criação de VLANs com Python 3 e Netmiko

O script se conecta via SSH a um switch Cisco IOS e usa o laço `for n in range(2, 20)` para configurar **18 VLANs, da 2 à 19**. A cada volta, ele usa o número da VLAN para definir seu nome, de `Python_VLAN_2` a `Python_VLAN_19`.

## Instalação

No Ubuntu, instale o Python 3 e o Netmiko diretamente pelo terminal.

```bash
sudo apt update
sudo apt install python3 python3-netmiko
```

## Como usar

1. Salve o código como `criar_vlans.py` e ajuste o IP do switch no campo `ip`.
2. Revise o intervalo de VLANs. O script também configura a Loopback0 com `1.1.1.1/24`. Se quiser configurar apenas as VLANs, remova esse bloco antes de executar.
3. Na pasta do script, execute o comando abaixo.

   ```bash
   python3 criar_vlans.py
   ```

4. Informe o usuário e a senha de uma conta com acesso SSH e permissão para configurar o switch.
5. No switch, execute `show vlan brief` para conferir os IDs e os nomes das VLANs.
