"""Interface de console para o projeto Central de Avisos."""

import argparse

from src.notificacoes import Notificacao, central_demo


def main() -> None:
    parser = argparse.ArgumentParser(description="Simula um aviso acadêmico.")
    parser.add_argument("canal", help="e-mail, sms ou push")
    parser.add_argument("destino", help="Caixa postal, telefone ou token")
    parser.add_argument("mensagem", help="Texto do aviso")
    args = parser.parse_args()

    try:
        recibo = central_demo().despachar(
            args.canal, Notificacao(args.destino, args.mensagem)
        )
    except ValueError as erro:
        parser.error(str(erro))

    print(f"Simulação concluída | canal={recibo.canal} | protocolo={recibo.protocolo}")


if __name__ == "__main__":
    main()
