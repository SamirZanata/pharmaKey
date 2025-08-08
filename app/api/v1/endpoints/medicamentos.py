"""
Endpoints para consulta de informações de medicamentos.
Define as rotas da API e lida com requisições HTTP.
"""

from fastapi import APIRouter, HTTPException, Path, Query, status
from fastapi.responses import JSONResponse
from typing import Optional
import logging

from app.api.v1.schemas.medicamento_schema import (
    MedicamentoResponse, ErrorResponse
)
from app.api.v1.services.medicamento_service import medicamento_service

# Configuração de logging
logger = logging.getLogger(__name__)

# Router para medicamentos
router = APIRouter(
    prefix="/medicamentos",
    tags=["medicamentos"],
    responses={
        404: {"model": ErrorResponse, "description": "Medicamento não encontrado"},
        500: {"model": ErrorResponse, "description": "Erro interno do servidor"},
    },
)


@router.get(
    "/{nome_medicamento}",
    response_model=MedicamentoResponse,
    status_code=status.HTTP_200_OK,
    summary="Buscar medicamento por nome",
    description="Retorna informações completas de um medicamento específico pelo nome.",
    response_description="Informações detalhadas do medicamento",
)
async def buscar_medicamento(
    nome_medicamento: str = Path(
        ...,
        title="Nome do Medicamento",
        description="Nome do medicamento a ser pesquisado",
        min_length=1,
        max_length=200,
        example="paracetamol"
    ),
    formato: Optional[str] = Query(
        None,
        alias="format",
        description="Formato de resposta (json)",
        pattern="^json$"
    )
) -> MedicamentoResponse:
    """
    Busca informações completas de um medicamento por nome.
    
    - **nome_medicamento**: Nome do medicamento (obrigatório)
    - **format**: Formato da resposta (opcional, padrão: json)
    
    Retorna todas as informações disponíveis sobre o medicamento incluindo:
    - Dados básicos (nome, tipo, forma farmacêutica)
    - Informações dos laboratórios
    - Composição e dosagem
    - Indicações e contraindicações
    - Efeitos colaterais
    - Informações de prescrição
    """
    try:
        logger.info(f"Recebida requisição para medicamento: {nome_medicamento}")
        
        # Busca o medicamento
        medicamento = await medicamento_service.buscar_medicamento(nome_medicamento)
        
        if not medicamento:
            logger.warning(f"Medicamento não encontrado: {nome_medicamento}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={
                    "detail": f"Medicamento '{nome_medicamento}' não encontrado na base de dados",
                    "error_code": "MEDICATION_NOT_FOUND",
                    "suggestions": [
                        "Verifique a grafia do nome do medicamento",
                        "Tente usar apenas o princípio ativo",
                        "Consulte a lista de medicamentos disponíveis"
                    ]
                }
            )
        
        # Converte o modelo para schema Pydantic
        medicamento_response = MedicamentoResponse(
            nome=medicamento.nome,
            tipo=medicamento.tipo,
            forma_farmaceutica=medicamento.forma_farmaceutica,
            laboratorios=[
                {
                    "nome_lab": lab.nome_lab,
                    "ativo": lab.ativo,
                    "cnpj": lab.cnpj,
                    "pais": lab.pais,
                    "sede": lab.sede
                }
                for lab in medicamento.laboratorios
            ],
            composicao=medicamento.composicao,
            dosagem={
                "informacao": medicamento.dosagem.informacao,
                "detalhes": medicamento.dosagem.detalhes
            },
            dose_maxima={
                "informacao": medicamento.dose_maxima.informacao,
                "detalhes": medicamento.dose_maxima.detalhes
            },
            indicacoes=medicamento.indicacoes,
            contraindicacoes=medicamento.contraindicacoes,
            efeitos_colaterais=medicamento.efeitos_colaterais,
            prescricao={
                "necessaria": medicamento.prescricao.necessaria,
                "tipo": medicamento.prescricao.tipo,
                "cor_receita": medicamento.prescricao.cor_receita,
                "numero_vias": medicamento.prescricao.numero_vias,
                "retencao_receita": medicamento.prescricao.retencao_receita,
                "observacoes": medicamento.prescricao.observacoes
            }
        )
        
        logger.info(f"Medicamento encontrado e retornado: {medicamento.nome}")
        return medicamento_response
        
    except HTTPException:
        # Re-levanta HTTPExceptions (erros esperados)
        raise
        
    except ValueError as ve:
        logger.error(f"Erro de validação para medicamento {nome_medicamento}: {str(ve)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "detail": f"Dados inválidos para o medicamento: {str(ve)}",
                "error_code": "VALIDATION_ERROR"
            }
        )
        
    except Exception as e:
        logger.error(f"Erro interno ao buscar medicamento {nome_medicamento}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "detail": "Erro interno do servidor. Tente novamente mais tarde.",
                "error_code": "INTERNAL_SERVER_ERROR"
            }
        )


@router.get(
    "/validar/{nome_medicamento}",
    status_code=status.HTTP_200_OK,
    summary="Validar existência de medicamento",
    description="Valida se um medicamento existe na base de dados sem retornar todas as informações.",
)
async def validar_medicamento(
    nome_medicamento: str = Path(
        ...,
        title="Nome do Medicamento",
        description="Nome do medicamento a ser validado",
        min_length=1,
        max_length=200,
        example="paracetamol"
    )
) -> dict:
    """
    Valida se um medicamento existe na base de dados.
    
    Endpoint útil para validação rápida sem transferir todos os dados.
    
    - **nome_medicamento**: Nome do medicamento a ser validado
    
    Retorna:
    - exists: Boolean indicando se o medicamento existe
    - name: Nome do medicamento pesquisado
    """
    try:
        logger.info(f"Validando existência do medicamento: {nome_medicamento}")
        
        existe = await medicamento_service.validar_medicamento_existe(nome_medicamento)
        
        resultado = {
            "exists": existe,
            "name": nome_medicamento,
            "message": f"Medicamento '{nome_medicamento}' {'encontrado' if existe else 'não encontrado'}"
        }
        
        logger.info(f"Validação concluída: {resultado}")
        return resultado
        
    except Exception as e:
        logger.error(f"Erro ao validar medicamento {nome_medicamento}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "detail": "Erro interno do servidor durante validação",
                "error_code": "VALIDATION_ERROR"
            }
        )


@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    summary="Listar medicamentos disponíveis",
    description="Retorna lista de medicamentos disponíveis na base de dados.",
)
async def listar_medicamentos_disponiveis() -> dict:
    """
    Lista os medicamentos disponíveis na base de dados.
    
    Endpoint útil para descobrir quais medicamentos estão disponíveis.
    
    Retorna:
    - medicamentos: Lista com nomes dos medicamentos disponíveis
    - total: Total de medicamentos na base
    """
    try:
        # Lista medicamentos disponíveis (simulado)
        medicamentos_disponiveis = [
            "paracetamol",
            "amoxicilina", 
            "dipirona",
            "ibuprofeno"  # Este vem da API externa simulada
        ]
        
        resultado = {
            "medicamentos": medicamentos_disponiveis,
            "total": len(medicamentos_disponiveis),
            "message": "Lista de medicamentos disponíveis na base de dados"
        }
        
        logger.info("Lista de medicamentos retornada com sucesso")
        return resultado
        
    except Exception as e:
        logger.error(f"Erro ao listar medicamentos: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "detail": "Erro interno do servidor ao listar medicamentos",
                "error_code": "LIST_ERROR"
            }
        )
