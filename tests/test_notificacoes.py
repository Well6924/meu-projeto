import unittest
from unittest.mock import Mock

from src.notificacoes import (
    AdaptadorEmail,
    AdaptadorPush,
    AdaptadorSMS,
    GatewaySMS,
    Notificacao,
    Recibo,
    ServicoEmail,
    ServicoPush,
    central_demo,
)


class TesteAdaptadores(unittest.TestCase):
    def test_email_traduz_argumentos_e_recibo(self):
        provedor = Mock(spec=ServicoEmail)
        provedor.postar.return_value = {"id": "E-42"}
        recibo = AdaptadorEmail(provedor).enviar(Notificacao("caixa", "Prova"))
        provedor.postar.assert_called_once_with(
            caixa="caixa", assunto="Aviso acadêmico", corpo="Prova"
        )
        self.assertEqual(recibo, Recibo("e-mail", "E-42"))

    def test_sms_traduz_protocolo_numerico(self):
        provedor = Mock(spec=GatewaySMS)
        provedor.transmitir.return_value = 42
        recibo = AdaptadorSMS(provedor).enviar(Notificacao("telefone", "Prova"))
        provedor.transmitir.assert_called_once_with("telefone", "Prova")
        self.assertEqual(recibo, Recibo("sms", "42"))

    def test_push_empacota_a_mensagem(self):
        provedor = Mock(spec=ServicoPush)
        provedor.publicar.return_value = "push/42"
        recibo = AdaptadorPush(provedor).enviar(Notificacao("token", "Prova"))
        provedor.publicar.assert_called_once_with("token", {"texto": "Prova"})
        self.assertEqual(recibo, Recibo("push", "push/42"))

    def test_central_seleciona_os_tres_canais(self):
        central = central_demo()
        for canal, protocolo in (("e-mail", "EM-001"), ("sms", "201"), ("push", "push/301")):
            with self.subTest(canal=canal):
                recibo = central.despachar(canal, Notificacao("destino", "Prova"))
                self.assertEqual(recibo, Recibo(canal, protocolo))

    def test_canal_desconhecido(self):
        with self.assertRaisesRegex(ValueError, "Canal inválido"):
            central_demo().despachar("fax", Notificacao("ramal", "Prova"))

    def test_destino_ou_mensagem_vazios(self):
        for destino, mensagem in ((" ", "Prova"), ("caixa", " ")):
            with self.subTest(destino=destino, mensagem=mensagem):
                with self.assertRaisesRegex(ValueError, "obrigatórios"):
                    central_demo().despachar("sms", Notificacao(destino, mensagem))


if __name__ == "__main__":
    unittest.main()
