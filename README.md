# Central de Avisos Acadêmicos

Prova de conceito em Python 3.10 ou superior, com a biblioteca padrão. O padrão Adapter traduz os pedidos e recibos de três provedores simulados. Observer faz parte da arquitetura projetada para histórico em memória.

## Execução

Na raiz do projeto, execute:

```sh
python main.py e-mail turma@exemplo.org "A sala da aula mudou."
python main.py sms +5588999990000 "A sala da aula mudou."
python main.py push dispositivo-42 "A sala da aula mudou."
python -m unittest discover -s tests -v
```

Os três provedores devolvem protocolos de demonstração. Os contatos e o token acima são exemplos para uso local. Para conferir as adaptações, os testes verificam os argumentos enviados aos provedores e os recibos devolvidos.

## Arquivos

- `main.py` recebe os argumentos de console.
- `src/notificacoes.py` implementa os modelos, a central, os adaptadores e os provedores simulados.
- `tests/test_notificacoes.py` cobre a seleção do canal, a validação e as adaptações.
