
### Pré-requisitos

- Python 2.7 no computador que executa o script.
- IP do roteador acessível pela rede.
- Usuário, Telnet e enable secret configurados no roteador:

```
conf t
 username admin secret <SENHA_DO_USUARIO>
 enable secret cisco
 line vty 0 4
  login local
  transport input ssh telnet
end
```


### Como usar

1. Altere a variável `HOST` para o IP do seu roteador.
2. Execute:

```
python2 pythonR1script1.py
```

3. Informe o usuário e a senha quando solicitado.

> Use somente em laboratório: o Telnet envia a senha em texto claro.
> O script envia `cisco` como senha de enable.
