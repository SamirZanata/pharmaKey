"""
Serviços para consulta de informações de medicamentos via IA.
Utiliza Groq (gratuito) para buscar informações estruturadas sobre medicamentos.
"""

import asyncio
import json
import logging
import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from groq import AsyncGroq

from app.api.v1.models.medicamento import (
    Medicamento, Laboratorio, Dosagem, DoseMaxima, Prescricao
)

# Carregar variáveis de ambiente
load_dotenv()

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MedicamentoService:
    """Serviço para consulta de informações de medicamentos via IA."""
    
    def __init__(self):
        """Inicializa o serviço com configurações da IA Groq."""
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.ai_model = os.getenv("AI_MODEL", "llama-3.1-70b-versatile")
        self.ai_temperature = float(os.getenv("AI_TEMPERATURE", "0.1"))
        self.ai_max_tokens = int(os.getenv("AI_MAX_TOKENS", "1500"))
        
        # Sempre criar base simulada como fallback
        self._medicamentos_db = self._criar_base_dados_simulada()
        
        if not self.groq_api_key:
            logger.warning("⚠️ GROQ_API_KEY não configurada. Usando apenas dados simulados.")
            logger.info("💡 Para usar IA gratuita, obtenha uma chave em: https://console.groq.com/keys")
            self.use_ai = False
        else:
            self.client = AsyncGroq(api_key=self.groq_api_key)
            self.use_ai = True
            logger.info("✅ Serviço configurado para usar Groq (IA gratuita) com fallback")
    
    def _criar_base_dados_simulada(self) -> dict:
        """Cria uma base de dados simulada com alguns medicamentos."""
        return {
            "paracetamol": Medicamento(
                nome="Paracetamol",
                tipo="genérico",
                forma_farmaceutica=["comprimido", "gotas", "xarope"],
                laboratorios=[
                    Laboratorio(
                        nome_lab="EMS",
                        ativo=True,
                        cnpj="57.507.378/0003-65",
                        pais="Brasil",
                        sede="São Paulo, SP"
                    ),
                    Laboratorio(
                        nome_lab="Medley",
                        ativo=True,
                        cnpj="48.435.379/0001-41",
                        pais="Brasil",
                        sede="Rio de Janeiro, RJ"
                    )
                ],
                composicao="Paracetamol 500mg",
                dosagem=Dosagem(
                    informacao="1 comprimido a cada 6-8 horas",
                    detalhes="Não exceder 4g por dia. Tomar preferencialmente após as refeições."
                ),
                dose_maxima=DoseMaxima(
                    informacao="4g por dia (8 comprimidos de 500mg)",
                    detalhes="Risco de hepatotoxicidade em doses elevadas. Monitorar função hepática."
                ),
                indicacoes=["Dor leve a moderada", "Febre", "Cefaleia", "Dor muscular"],
                contraindicacoes=[
                    "Hipersensibilidade ao paracetamol",
                    "Insuficiência hepática grave",
                    "Alcoolismo crônico"
                ],
                efeitos_colaterais=[
                    "Náusea (raro)",
                    "Vômito (raro)",
                    "Reações alérgicas cutâneas",
                    "Hepatotoxicidade (overdose)"
                ],
                prescricao=Prescricao(
                    necessaria=False,
                    tipo="Medicamento Isento de Prescrição (MIP)",
                    cor_receita="branca",
                    numero_vias=1,
                    retencao_receita=False,
                    observacoes="Medicamento de venda livre. Manter fora do alcance de crianças."
                )
            ),
            "amoxicilina": Medicamento(
                nome="Amoxicilina",
                tipo="genérico",
                forma_farmaceutica=["cápsula", "comprimido", "suspensão"],
                laboratorios=[
                    Laboratorio(
                        nome_lab="Eurofarma",
                        ativo=True,
                        cnpj="61.190.096/0001-92",
                        pais="Brasil",
                        sede="São Paulo, SP"
                    )
                ],
                composicao="Amoxicilina 500mg",
                dosagem=Dosagem(
                    informacao="1 cápsula a cada 8 horas por 7-10 dias",
                    detalhes="Tomar com água, pode ser administrado com ou sem alimentos."
                ),
                dose_maxima=DoseMaxima(
                    informacao="4g por dia em casos graves",
                    detalhes="Dose usual: 1,5g/dia. Ajustar conforme gravidade da infecção."
                ),
                indicacoes=[
                    "Infecções bacterianas do trato respiratório",
                    "Infecções do trato urinário",
                    "Infecções de pele e tecidos moles",
                    "Otite média"
                ],
                contraindicacoes=[
                    "Hipersensibilidade à amoxicilina",
                    "Hipersensibilidade às penicilinas",
                    "Mononucleose infecciosa"
                ],
                efeitos_colaterais=[
                    "Diarreia",
                    "Náusea",
                    "Vômito",
                    "Reações alérgicas",
                    "Candidíase oral"
                ],
                prescricao=Prescricao(
                    necessaria=True,
                    tipo="Receita Branca",
                    cor_receita="branca",
                    numero_vias=2,
                    retencao_receita=False,
                    observacoes="Antibiótico sujeito a prescrição médica. Completar o tratamento mesmo com melhora dos sintomas."
                )
            ),
            "dipirona": Medicamento(
                nome="Dipirona",
                tipo="genérico",
                forma_farmaceutica=["comprimido", "gotas", "solução injetável"],
                laboratorios=[
                    Laboratorio(
                        nome_lab="Sanofi",
                        ativo=True,
                        cnpj="02.685.377/0008-23",
                        pais="França",
                        sede="Paris, França"
                    )
                ],
                composicao="Dipirona sódica 500mg",
                dosagem=Dosagem(
                    informacao="1-2 comprimidos a cada 6-8 horas",
                    detalhes="Dose máxima: 4g/dia. Ajustar dose conforme intensidade da dor."
                ),
                dose_maxima=DoseMaxima(
                    informacao="4g por dia",
                    detalhes="Monitorar sinais de agranulocitose. Evitar uso prolongado."
                ),
                indicacoes=["Dor intensa", "Febre alta", "Cólicas"],
                contraindicacoes=[
                    "Hipersensibilidade à dipirona",
                    "Porfiria aguda intermitente",
                    "Deficiência da glicose-6-fosfato desidrogenase",
                    "Gravidez (especialmente 1º e 3º trimestres)"
                ],
                efeitos_colaterais=[
                    "Agranulocitose (raro)",
                    "Hipotensão",
                    "Reações alérgicas",
                    "Náusea"
                ],
                prescricao=Prescricao(
                    necessaria=False,
                    tipo="Medicamento Isento de Prescrição (MIP)",
                    cor_receita="branca",
                    numero_vias=1,
                    retencao_receita=False,
                    observacoes="Uso adulto. Medicamento de venda livre."
                )
            )
        }
    
    async def buscar_medicamento(self, nome: str) -> Optional[Medicamento]:
        """
        Busca informações de um medicamento por nome usando IA.
        
        Args:
            nome: Nome do medicamento a ser pesquisado
            
        Returns:
            Objeto Medicamento com as informações ou None se não encontrado
        """
        try:
            nome_normalizado = nome.lower().strip()
            logger.info(f"🔍 Buscando medicamento: {nome_normalizado}")
            
            if self.use_ai:
                # Primeiro tenta IA
                try:
                    medicamento = await self._consultar_ia(nome_normalizado)
                    if medicamento:
                        logger.info(f"✅ Medicamento encontrado via IA: {medicamento.nome}")
                        return medicamento
                except Exception as e:
                    logger.warning(f"⚠️ Falha na IA, usando fallback: {str(e)}")
                
                # Fallback para dados simulados se IA falhar
                medicamento = self._medicamentos_db.get(nome_normalizado)
                if medicamento:
                    logger.info(f"✅ Medicamento encontrado (fallback): {medicamento.nome}")
                    return medicamento
                else:
                    logger.warning(f"❌ Medicamento não encontrado: {nome}")
                    return None
            else:
                # Apenas dados simulados
                medicamento = self._medicamentos_db.get(nome_normalizado)
                if medicamento:
                    logger.info(f"✅ Medicamento encontrado (simulado): {medicamento.nome}")
                    return medicamento
                else:
                    logger.warning(f"❌ Medicamento não encontrado (simulado): {nome}")
                    return None
                
        except Exception as e:
            logger.error(f"💥 Erro ao buscar medicamento {nome}: {str(e)}")
            raise
    
    async def _consultar_ia(self, nome: str) -> Optional[Medicamento]:
        """
        Consulta informações de medicamento usando IA (Groq).
        
        Args:
            nome: Nome do medicamento
            
        Returns:
            Medicamento encontrado ou None
        """
        try:
            logger.info(f"🤖 Consultando Groq para medicamento: {nome}")
            
            # Prompt estruturado para a IA
            prompt = self._criar_prompt_medicamento(nome)
            
            # Chamada para a IA Groq
            response = await self.client.chat.completions.create(
                model=self.ai_model,
                messages=[
                    {
                        "role": "system",
                        "content": """Você é um farmacêutico especialista que fornece informações precisas sobre medicamentos.
                        Retorne APENAS um JSON válido com as informações solicitadas.
                        Se o medicamento não existir ou você não tiver certeza, retorne: {"erro": "medicamento_nao_encontrado"}"""
                    },
                    {
                        "role": "user", 
                        "content": prompt
                    }
                ],
                temperature=self.ai_temperature,
                max_tokens=self.ai_max_tokens
            )
            
            # Processa a resposta da IA
            resposta_text = response.choices[0].message.content.strip()
            logger.info(f"📝 Resposta da IA recebida (primeiros 200 chars): {resposta_text[:200]}...")
            
            # Remove blocos de código markdown se existirem
            if resposta_text.startswith("```"):
                # Remove ``` no início e fim
                lines = resposta_text.split('\n')
                # Remove primeira linha com ```
                if lines[0].startswith("```"):
                    lines = lines[1:]
                # Remove última linha com ```
                if lines[-1].strip() == "```":
                    lines = lines[:-1]
                resposta_text = '\n'.join(lines)
            
            # Parse do JSON retornado pela IA
            try:
                dados_medicamento = json.loads(resposta_text)
                
                # Verifica se a IA retornou erro
                if "erro" in dados_medicamento:
                    logger.warning(f"⚠️ IA retornou erro: {dados_medicamento['erro']}")
                    return None
                
                # Converte os dados da IA para objeto Medicamento
                medicamento = self._converter_dados_ia_para_medicamento(dados_medicamento)
                return medicamento
                
            except json.JSONDecodeError as e:
                logger.error(f"❌ Erro ao fazer parse da resposta da IA: {e}")
                logger.error(f"📄 Resposta da IA: {resposta_text}")
                return None
                
        except Exception as e:
            logger.error(f"💥 Erro na consulta à IA: {str(e)}")
            return None
    
    def _criar_prompt_medicamento(self, nome: str) -> str:
        """
        Cria o prompt estruturado para consulta de medicamento à IA.
        
        Args:
            nome: Nome do medicamento
            
        Returns:
            Prompt formatado para a IA
        """
        return f"""Dados sobre medicamento "{nome}" em JSON:

{{
    "nome": "Nome do medicamento",
    "tipo": "genérico",
    "forma_farmaceutica": ["comprimido"],
    "laboratorios": [{{"nome_lab": "EMS", "ativo": true, "pais": "Brasil"}}],
    "composicao": "Substância ativa + dosagem",
    "dosagem": {{"informacao": "Como usar"}},
    "dose_maxima": {{"informacao": "Dose máxima"}},
    "indicacoes": ["Dor", "Febre"],
    "contraindicacoes": ["Alergia"],
    "efeitos_colaterais": ["Náusea"],
    "prescricao": {{
        "necessaria": false,
        "tipo": "MIP",
        "cor_receita": "branca",
        "numero_vias": 1,
        "retencao_receita": false,
        "observacoes": "Venda livre"
    }}
}}

CORES DE RECEITA:
- "branca": Receita comum/MIP
- "azul": Receita de controle especial  
- "amarela": Receita de antimicrobianos
- "notificacao_a": Notificação A (entorpecentes)
- "notificacao_b": Notificação B (psicotrópicos)

Se não conhecer: {{"erro": "medicamento_nao_encontrado"}}"""
    
    def _converter_dados_ia_para_medicamento(self, dados: Dict[str, Any]) -> Medicamento:
        """
        Converte dados da IA para objeto Medicamento.
        
        Args:
            dados: Dicionário com dados da IA
            
        Returns:
            Objeto Medicamento estruturado
        """
        # Converte laboratórios
        laboratorios = []
        for lab_data in dados.get("laboratorios", []):
            laboratorio = Laboratorio(
                nome_lab=lab_data.get("nome_lab", ""),
                ativo=lab_data.get("ativo", True),
                cnpj=lab_data.get("cnpj"),
                pais=lab_data.get("pais", "Brasil"),
                sede=lab_data.get("sede")
            )
            laboratorios.append(laboratorio)
        
        # Converte dosagem
        dosagem_data = dados.get("dosagem", {})
        dosagem = Dosagem(
            informacao=dosagem_data.get("informacao", ""),
            detalhes=dosagem_data.get("detalhes")
        )
        
        # Converte dose máxima
        dose_maxima_data = dados.get("dose_maxima", {})
        dose_maxima = DoseMaxima(
            informacao=dose_maxima_data.get("informacao", ""),
            detalhes=dose_maxima_data.get("detalhes")
        )
        
        # Converte prescrição
        prescricao_data = dados.get("prescricao", {})
        prescricao = Prescricao(
            necessaria=prescricao_data.get("necessaria", False),
            tipo=prescricao_data.get("tipo", ""),
            cor_receita=prescricao_data.get("cor_receita", "branca"),
            numero_vias=prescricao_data.get("numero_vias", 1),
            retencao_receita=prescricao_data.get("retencao_receita", False),
            observacoes=prescricao_data.get("observacoes", "")
        )
        
        # Cria objeto Medicamento
        medicamento = Medicamento(
            nome=dados.get("nome", ""),
            tipo=dados.get("tipo", "genérico"),
            forma_farmaceutica=dados.get("forma_farmaceutica", []),
            laboratorios=laboratorios,
            composicao=dados.get("composicao", ""),
            dosagem=dosagem,
            dose_maxima=dose_maxima,
            indicacoes=dados.get("indicacoes", []),
            contraindicacoes=dados.get("contraindicacoes", []),
            efeitos_colaterais=dados.get("efeitos_colaterais", []),
            prescricao=prescricao
        )
        
        return medicamento
    
    async def validar_medicamento_existe(self, nome: str) -> bool:
        """
        Valida se um medicamento existe na base de dados.
        
        Args:
            nome: Nome do medicamento
            
        Returns:
            True se existe, False caso contrário
        """
        medicamento = await self.buscar_medicamento(nome)
        return medicamento is not None


# Instância global do serviço
medicamento_service = MedicamentoService()
