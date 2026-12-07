from abc import ABC, abstractmethod
from libs.programador import Programador

class LogHistorico(ABC):

    @abstractmethod
    def guardaLog(self, nomFich):
        pass