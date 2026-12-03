"""Prova de conceito do padrão Adapter para três provedores simulados."""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Notificacao:
    destino: str
    mensagem: str


@dataclass(frozen=True)
class Recibo:
    canal: str
    protocolo: str


class CanalNotificacao(ABC):
    @abstractmethod
    def enviar(self, notificacao: Notificacao) -> Recibo:
        """Converte o resultado do provedor em um recibo comum."""


class ServicoEmail:
    def postar(self, *, caixa: str, assunto: str, corpo: str) -> dict[str, str]:
        return {"id": "EM-001"}


class GatewaySMS:
    def transmitir(self, numero: str, texto: str) -> int:
        return 201


class ServicoPush:
    def publicar(self, dispositivo: str, dados: dict[str, str]) -> str:
        return "push/301"


class AdaptadorEmail(CanalNotificacao):
    def __init__(self, provedor: ServicoEmail) -> None:
        self._provedor = provedor

    def enviar(self, notificacao: Notificacao) -> Recibo:
        resposta = self._provedor.postar(
            caixa=notificacao.destino,
            assunto="Aviso acadêmico",
            corpo=notificacao.mensagem,
        )
        return Recibo("e-mail", resposta["id"])


class AdaptadorSMS(CanalNotificacao):
    def __init__(self, provedor: GatewaySMS) -> None:
        self._provedor = provedor

    def enviar(self, notificacao: Notificacao) -> Recibo:
        codigo = self._provedor.transmitir(
            notificacao.destino, notificacao.mensagem
        )
        return Recibo("sms", str(codigo))


class AdaptadorPush(CanalNotificacao):
    def __init__(self, provedor: ServicoPush) -> None:
        self._provedor = provedor

    def enviar(self, notificacao: Notificacao) -> Recibo:
        protocolo = self._provedor.publicar(
            notificacao.destino, {"texto": notificacao.mensagem}
        )
        return Recibo("push", protocolo)


class CentralNotificacoes:
    def __init__(self, canais: dict[str, CanalNotificacao]) -> None:
        self._canais = canais.copy()

    def despachar(self, canal: str, notificacao: Notificacao) -> Recibo:
        adaptador = self._canais.get(canal.strip().lower())
        if adaptador is None:
            raise ValueError("Canal inválido. Use e-mail, sms ou push.")
        if not notificacao.destino.strip() or not notificacao.mensagem.strip():
            raise ValueError("Destino e mensagem são obrigatórios.")
        return adaptador.enviar(notificacao)


def central_demo() -> CentralNotificacoes:
    return CentralNotificacoes(
        {
            "e-mail": AdaptadorEmail(ServicoEmail()),
            "sms": AdaptadorSMS(GatewaySMS()),
            "push": AdaptadorPush(ServicoPush()),
        }
    )
