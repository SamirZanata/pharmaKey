"""
Schemas Pydantic para validação de dados de entrada e saída da API.
Define os modelos de validação e serialização para medicamentos.
"""

from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
from enum import Enum


class TipoMedicamento(str, Enum):
    """Enum para tipos de medicamento."""
    GENERICO = "genérico"
    SIMILAR = "similar"
    REFERENCIA = "referência"


class LaboratorioSchema(BaseModel):
    """Schema para validação de dados do laboratório."""
    nome_lab: str = Field(..., min_length=1, max_length=200, description="Nome do laboratório")
    ativo: bool = Field(..., description="Se o laboratório está ativo")
    cnpj: Optional[str] = Field(None, pattern=r"^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$", description="CNPJ do laboratório")
    pais: str = Field(default="Brasil", min_length=1, max_length=100, description="País do laboratório")
    sede: Optional[str] = Field(None, max_length=200, description="Sede do laboratório")

    model_config = {
        "json_schema_extra": {
            "example": {
                "nome_lab": "Laboratório Exemplo",
                "ativo": True,
                "cnpj": "12.345.678/0001-90",
                "pais": "Brasil",
                "sede": "São Paulo, SP"
            }
        }
    }


class DosagemSchema(BaseModel):
    """Schema para validação de dados de dosagem."""
    informacao: str = Field(..., min_length=1, max_length=500, description="Informação sobre dosagem")
    detalhes: Optional[str] = Field(None, max_length=1000, description="Detalhes adicionais sobre dosagem")

    model_config = {
        "json_schema_extra": {
            "example": {
                "informacao": "1 comprimido a cada 8 horas",
                "detalhes": "Tomar após as refeições com água"
            }
        }
    }


class DoseMaximaSchema(BaseModel):
    """Schema para validação de dados de dose máxima."""
    informacao: str = Field(..., min_length=1, max_length=500, description="Informação sobre dose máxima")
    detalhes: Optional[str] = Field(None, max_length=1000, description="Detalhes sobre dose máxima")

    model_config = {
        "json_schema_extra": {
            "example": {
                "informacao": "Máximo 3 comprimidos por dia",
                "detalhes": "Não exceder 24 horas entre doses"
            }
        }
    }


class CorReceita(str, Enum):
    """Enum para cores de receita médica."""
    BRANCA = "branca"
    AZUL = "azul"
    AMARELA = "amarela"
    ESPECIAL = "especial"
    NOTIFICACAO_A = "notificacao_a"
    NOTIFICACAO_B = "notificacao_b"


class PrescricaoSchema(BaseModel):
    """Schema para validação de dados de prescrição."""
    necessaria: bool = Field(..., description="Se prescrição médica é necessária")
    tipo: str = Field(..., min_length=1, max_length=100, description="Tipo de receita")
    cor_receita: CorReceita = Field(..., description="Cor da receita médica")
    numero_vias: int = Field(..., ge=1, le=3, description="Número de vias da receita (1-3)")
    retencao_receita: bool = Field(..., description="Se a receita deve ser retida na farmácia")
    observacoes: str = Field(..., min_length=1, max_length=1000, description="Observações sobre prescrição")

    model_config = {
        "json_schema_extra": {
            "example": {
                "necessaria": True,
                "tipo": "Receita de Controle Especial",
                "cor_receita": "branca",
                "numero_vias": 2,
                "retencao_receita": False,
                "observacoes": "Manter receita médica para eventual fiscalização"
            }
        }
    }


class MedicamentoSchema(BaseModel):
    """Schema principal para validação de dados do medicamento."""
    nome: str = Field(..., min_length=1, max_length=200, description="Nome do medicamento")
    tipo: TipoMedicamento = Field(..., description="Tipo do medicamento")
    forma_farmaceutica: List[str] = Field(..., min_items=1, description="Lista de formas farmacêuticas")
    laboratorios: List[LaboratorioSchema] = Field(..., min_items=1, description="Lista de laboratórios")
    composicao: str = Field(..., min_length=1, max_length=1000, description="Composição do medicamento")
    dosagem: DosagemSchema = Field(..., description="Informações de dosagem")
    dose_maxima: DoseMaximaSchema = Field(..., description="Informações de dose máxima")
    indicacoes: List[str] = Field(..., min_items=1, description="Lista de indicações")
    contraindicacoes: List[str] = Field(..., min_items=0, description="Lista de contraindicações")
    efeitos_colaterais: List[str] = Field(..., min_items=0, description="Lista de efeitos colaterais")
    prescricao: PrescricaoSchema = Field(..., description="Informações de prescrição")

    @field_validator('forma_farmaceutica')
    @classmethod
    def validar_forma_farmaceutica(cls, v):
        """Valida se as formas farmacêuticas são válidas."""
        formas_validas = [
            "comprimido", "cápsula", "gotas", "xarope", "solução", "suspensão",
            "suspensão oral", "solução oral", "pomada", "creme", "gel", "spray", 
            "aerossol", "injetável", "ampola", "frasco-ampola", "sachê", 
            "supositório", "óvulo", "adesivo", "injeção", "creme tópico",
            "gel tópico", "solução injetável", "comprimido revestido",
            "cápsula dura", "cápsula gelatinosa"
        ]
        
        for forma in v:
            if forma.lower() not in formas_validas:
                raise ValueError(f"Forma farmacêutica '{forma}' não é válida")
        return v

    @field_validator('indicacoes')
    @classmethod
    def validar_indicacoes(cls, v):
        """Valida se indicações não são vazias."""
        if not v:
            raise ValueError("Medicamento deve ter pelo menos uma indicação")
        
        for item in v:
            if not item.strip():
                raise ValueError("Item em indicações não pode ser vazio")
        return v

    @field_validator('contraindicacoes', 'efeitos_colaterais')
    @classmethod
    def validar_listas_nao_vazias(cls, v):
        """Valida se os itens das listas não são vazios."""
        for item in v:
            if not item.strip():
                raise ValueError("Item não pode ser vazio")
        return v

    model_config = {
        "use_enum_values": True,
        "json_schema_extra": {
            "example": {
                "nome": "Paracetamol",
                "tipo": "genérico",
                "forma_farmaceutica": ["comprimido", "gotas"],
                "laboratorios": [
                    {
                        "nome_lab": "EMS",
                        "ativo": True,
                        "cnpj": "57.507.378/0003-65",
                        "pais": "Brasil",
                        "sede": "São Paulo, SP"
                    }
                ],
                "composicao": "Paracetamol 500mg",
                "dosagem": {
                    "informacao": "1 comprimido a cada 6-8 horas",
                    "detalhes": "Não exceder 4g por dia"
                },
                "dose_maxima": {
                    "informacao": "4g por dia (8 comprimidos)",
                    "detalhes": "Risco de hepatotoxicidade em doses elevadas"
                },
                "indicacoes": ["Dor", "Febre"],
                "contraindicacoes": ["Hipersensibilidade ao paracetamol", "Insuficiência hepática grave"],
                "efeitos_colaterais": ["Náusea", "Vômito", "Reações alérgicas"],
                "prescricao": {
                    "necessaria": False,
                    "tipo": "Medicamento Isento de Prescrição",
                    "cor_receita": "branca",
                    "numero_vias": 1,
                    "retencao_receita": False,
                    "observacoes": "Medicamento de venda livre"
                }
            }
        }
    }


class MedicamentoResponse(MedicamentoSchema):
    """Schema de resposta para medicamentos."""
    pass


class ErrorResponse(BaseModel):
    """Schema para respostas de erro."""
    detail: str = Field(..., description="Detalhes do erro")
    error_code: str = Field(..., description="Código do erro")
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "detail": "Medicamento não encontrado",
                "error_code": "MEDICATION_NOT_FOUND"
            }
        }
    }
