"""
Bridge
======

Intencao:
    Separar uma abstracao da sua implementacao para que as duas possam variar
    independentemente.

Exemplo:
    Controles remotos diferentes podem controlar dispositivos diferentes sem
    criar uma classe para cada combinacao.
"""

from abc import ABC, abstractmethod


class Device(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def set_volume(self, volume):
        pass


class Tv(Device):
    def turn_on(self):
        print("TV ligada")

    def set_volume(self, volume):
        print(f"Volume da TV: {volume}")


class Speaker(Device):
    def turn_on(self):
        print("Caixa de som ligada")

    def set_volume(self, volume):
        print(f"Volume da caixa de som: {volume}")


class RemoteControl:
    def __init__(self, device):
        self.device = device

    def power(self):
        self.device.turn_on()

    def volume_up(self):
        self.device.set_volume(20)


if __name__ == "__main__":
    tv_remote = RemoteControl(Tv())
    tv_remote.power()
    tv_remote.volume_up()

    speaker_remote = RemoteControl(Speaker())
    speaker_remote.power()
    speaker_remote.volume_up()
