"""
Modelos de dados para medicamentos.
Define as classes que representam a estrutura dos dados de medicamentos.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Laboratorio:
    """Modelo de dados para informações do laboratório."""
    nome_lab: str
    ativo: bool
    cnpj: Optional[str] = None
    pais: str = "Brasil"
    sede: Optional[str] = None


@dataclass
class Dosagem:
    """Modelo de dados para informações de dosagem."""
    informacao: str
    detalhes: Optional[str] = None


@dataclass
class DoseMaxima:
    """Modelo de dados para informações de dose máxima."""
    informacao: str
    detalhes: Optional[str] = None


@dataclass
class Prescricao:
    """Modelo de dados para informações de prescrição."""
    necessaria: bool
    tipo: str
    cor_receita: str  # "branca", "azul", "amarela", "especial", "notificacao_a", "notificacao_b"
    numero_vias: int  # 1, 2, 3, etc.
    retencao_receita: bool  # Se a receita deve ser retida na farmácia
    observacoes: str


@dataclass
class Medicamento:
    """Modelo de dados principal para medicamentos."""
    nome: str
    tipo: str  # "genérico", "similar" ou "referência"
    forma_farmaceutica: List[str]
    laboratorios: List[Laboratorio]
    composicao: str
    dosagem: Dosagem
    dose_maxima: DoseMaxima
    indicacoes: List[str]
    contraindicacoes: List[str]
    efeitos_colaterais: List[str]
    prescricao: Prescricao

    def __post_init__(self):
        """Validação adicional após inicialização."""
        tipos_validos = ["genérico", "similar", "referência"]
        if self.tipo not in tipos_validos:
            raise ValueError(f"Tipo de medicamento deve ser um de: {tipos_validos}")
