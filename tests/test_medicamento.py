"""
Testes unitários para a API de medicamentos.
Garante a confiabilidade e qualidade da API PharmaKey.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch
import sys
import os

# Adicionar o diretório raiz ao path para importações
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app
from app.api.v1.models.medicamento import Medicamento, Laboratorio, Dosagem, DoseMaxima, Prescricao

# Cliente de teste
client = TestClient(app)


class TestMedicamentoAPI:
    """Classe de testes para endpoints de medicamentos."""
    
    def test_root_endpoint(self):
        """Testa o endpoint raiz da API."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "PharmaKey API 2.0" in data["message"]
        assert data["version"] == "2.0.0"
        assert "endpoints" in data
    
    def test_health_check(self):
        """Testa o endpoint de health check."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "PharmaKey API 2.0"
    
    def test_buscar_medicamento_paracetamol(self):
        """Testa busca por paracetamol (medicamento existente)."""
        response = client.get("/api/v1/medicamentos/paracetamol")
        assert response.status_code == 200
        
        data = response.json()
        assert data["nome"] == "Paracetamol"
        assert data["tipo"] == "genérico"
        assert "comprimido" in data["forma_farmaceutica"]
        assert len(data["laboratorios"]) > 0
        assert data["laboratorios"][0]["nome_lab"] == "EMS"
        assert data["composicao"] == "Paracetamol 500mg"
        assert "Dor leve a moderada" in data["indicacoes"]
        assert data["prescricao"]["necessaria"] == False
    
    def test_buscar_medicamento_amoxicilina(self):
        """Testa busca por amoxicilina (medicamento com prescrição)."""
        response = client.get("/api/v1/medicamentos/amoxicilina")
        assert response.status_code == 200
        
        data = response.json()
        assert data["nome"] == "Amoxicilina"
        assert data["tipo"] == "genérico"
        assert data["prescricao"]["necessaria"] == True
        assert data["prescricao"]["tipo"] == "Receita Branca"
        assert "Infecções bacterianas" in " ".join(data["indicacoes"])
    
    def test_buscar_medicamento_inexistente(self):
        """Testa busca por medicamento que não existe."""
        response = client.get("/api/v1/medicamentos/medicamento_inexistente")
        assert response.status_code == 404
        
        data = response.json()
        assert data["error_code"] == "MEDICATION_NOT_FOUND"
        assert "não encontrado" in data["detail"]
        assert "suggestions" in data
    
    def test_buscar_medicamento_nome_vazio(self):
        """Testa busca com nome vazio."""
        response = client.get("/api/v1/medicamentos/")
        # Retorna lista de medicamentos ou 404 dependendo da implementação
        assert response.status_code in [200, 404]
    
    def test_validar_medicamento_existente(self):
        """Testa validação de medicamento existente."""
        response = client.get("/api/v1/medicamentos/validar/paracetamol")
        assert response.status_code == 200
        
        data = response.json()
        assert data["exists"] == True
        assert data["name"] == "paracetamol"
        assert "encontrado" in data["message"]
    
    def test_validar_medicamento_inexistente(self):
        """Testa validação de medicamento inexistente."""
        response = client.get("/api/v1/medicamentos/validar/medicamento_inexistente")
        assert response.status_code == 200
        
        data = response.json()
        assert data["exists"] == False
        assert data["name"] == "medicamento_inexistente"
        assert "não encontrado" in data["message"]
    
    def test_listar_medicamentos(self):
        """Testa listagem de medicamentos disponíveis."""
        response = client.get("/api/v1/medicamentos/")
        assert response.status_code == 200
        
        data = response.json()
        assert "medicamentos" in data
        assert "total" in data
        assert isinstance(data["medicamentos"], list)
        assert data["total"] > 0
        assert "paracetamol" in data["medicamentos"]
    
    def test_buscar_medicamento_com_formato_json(self):
        """Testa busca com parâmetro de formato."""
        response = client.get("/api/v1/medicamentos/paracetamol?format=json")
        assert response.status_code == 200
        
        data = response.json()
        assert data["nome"] == "Paracetamol"
    
    def test_buscar_medicamento_formato_invalido(self):
        """Testa busca com formato inválido."""
        response = client.get("/api/v1/medicamentos/paracetamol?format=xml")
        assert response.status_code == 422  # Validation error
    
    def test_estrutura_resposta_medicamento(self):
        """Testa se a estrutura da resposta está completa."""
        response = client.get("/api/v1/medicamentos/paracetamol")
        assert response.status_code == 200
        
        data = response.json()
        
        # Campos obrigatórios
        required_fields = [
            "nome", "tipo", "forma_farmaceutica", "laboratorios",
            "composicao", "dosagem", "dose_maxima", "indicacoes",
            "contraindicacoes", "efeitos_colaterais", "prescricao"
        ]
        
        for field in required_fields:
            assert field in data, f"Campo '{field}' não encontrado na resposta"
        
        # Estrutura de laboratório
        lab = data["laboratorios"][0]
        lab_fields = ["nome_lab", "ativo", "pais"]
        for field in lab_fields:
            assert field in lab, f"Campo '{field}' não encontrado em laboratório"
        
        # Estrutura de dosagem
        dosagem_fields = ["informacao"]
        for field in dosagem_fields:
            assert field in data["dosagem"], f"Campo '{field}' não encontrado em dosagem"
        
        # Estrutura de prescrição
        prescricao_fields = ["necessaria", "tipo", "vias", "observacoes"]
        for field in prescricao_fields:
            assert field in data["prescricao"], f"Campo '{field}' não encontrado em prescrição"


class TestMedicamentoService:
    """Testes para o serviço de medicamentos."""
    
    @pytest.mark.asyncio
    async def test_medicamento_service_buscar_existente(self):
        """Testa busca através do serviço diretamente."""
        from app.api.v1.services.medicamento_service import medicamento_service
        
        medicamento = await medicamento_service.buscar_medicamento("paracetamol")
        assert medicamento is not None
        assert medicamento.nome == "Paracetamol"
        assert medicamento.tipo == "genérico"
    
    @pytest.mark.asyncio
    async def test_medicamento_service_buscar_inexistente(self):
        """Testa busca de medicamento inexistente através do serviço."""
        from app.api.v1.services.medicamento_service import medicamento_service
        
        medicamento = await medicamento_service.buscar_medicamento("medicamento_fantasma")
        assert medicamento is None
    
    @pytest.mark.asyncio
    async def test_medicamento_service_validar(self):
        """Testa validação através do serviço."""
        from app.api.v1.services.medicamento_service import medicamento_service
        
        existe = await medicamento_service.validar_medicamento_existe("paracetamol")
        assert existe == True
        
        nao_existe = await medicamento_service.validar_medicamento_existe("medicamento_fantasma")
        assert nao_existe == False


class TestMedicamentoModels:
    """Testes para os modelos de dados."""
    
    def test_laboratorio_model(self):
        """Testa criação do modelo Laboratorio."""
        lab = Laboratorio(
            nome_lab="Teste Lab",
            ativo=True,
            cnpj="12.345.678/0001-90",
            pais="Brasil",
            sede="São Paulo, SP"
        )
        
        assert lab.nome_lab == "Teste Lab"
        assert lab.ativo == True
        assert lab.cnpj == "12.345.678/0001-90"
        assert lab.pais == "Brasil"
    
    def test_medicamento_model_tipo_valido(self):
        """Testa criação de medicamento com tipo válido."""
        lab = Laboratorio(nome_lab="Teste", ativo=True, pais="Brasil")
        dosagem = Dosagem(informacao="1 comprimido")
        dose_maxima = DoseMaxima(informacao="4 comprimidos/dia")
        prescricao = Prescricao(
            necessaria=False,
            tipo="MIP",
            vias="1 via",
            observacoes="Venda livre"
        )
        
        medicamento = Medicamento(
            nome="Teste",
            tipo="genérico",
            forma_farmaceutica=["comprimido"],
            laboratorios=[lab],
            composicao="Teste 500mg",
            dosagem=dosagem,
            dose_maxima=dose_maxima,
            indicacoes=["Teste"],
            contraindicacoes=["Hipersensibilidade"],
            efeitos_colaterais=["Náusea"],
            prescricao=prescricao
        )
        
        assert medicamento.nome == "Teste"
        assert medicamento.tipo == "genérico"
    
    def test_medicamento_model_tipo_invalido(self):
        """Testa criação de medicamento com tipo inválido."""
        lab = Laboratorio(nome_lab="Teste", ativo=True, pais="Brasil")
        dosagem = Dosagem(informacao="1 comprimido")
        dose_maxima = DoseMaxima(informacao="4 comprimidos/dia")
        prescricao = Prescricao(
            necessaria=False,
            tipo="MIP",
            vias="1 via",
            observacoes="Venda livre"
        )
        
        with pytest.raises(ValueError):
            Medicamento(
                nome="Teste",
                tipo="tipo_invalido",  # Tipo inválido
                forma_farmaceutica=["comprimido"],
                laboratorios=[lab],
                composicao="Teste 500mg",
                dosagem=dosagem,
                dose_maxima=dose_maxima,
                indicacoes=["Teste"],
                contraindicacoes=["Hipersensibilidade"],
                efeitos_colaterais=["Náusea"],
                prescricao=prescricao
            )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
