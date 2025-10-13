# PharmaKey API 2.0 💊

Uma API moderna e robusta para consulta de informações de medicamentos, desenvolvida com FastAPI e seguindo as melhores práticas de desenvolvimento.

## 🚀 Características

- **FastAPI**: Framework moderno e de alta performance
- **Inteligência Artificial**: Integração com OpenAI GPT para consultas dinâmicas
- **Documentação Automática**: Swagger UI e ReDoc integrados
- **Validação Rigorosa**: Pydantic para validação de dados
- **Arquitetura Limpa**: Separação clara de responsabilidades
- **Fallback Inteligente**: Dados simulados quando IA não está disponível
- **Testes Abrangentes**: Cobertura completa de testes unitários
- **Containerização**: Docker pronto para produção
- **Logging Avançado**: Monitoramento completo de requisições
- **Tratamento de Erros**: Respostas consistentes e informativas

## 📋 Funcionalidades

### Endpoints Disponíveis

| Endpoint | Método | Descrição |
|----------|--------|-----------|
| `/` | GET | Informações gerais da API |
| `/health` | GET | Health check do sistema |
| `/api/v1/medicamentos/{nome}` | GET | Busca medicamento por nome |
| `/api/v1/medicamentos/validar/{nome}` | GET | Valida existência do medicamento |
| `/api/v1/medicamentos/` | GET | Lista medicamentos disponíveis |

### Informações Retornadas

Para cada medicamento, a API retorna:

- **Nome do Medicamento** (String)
- **Tipo**: "genérico", "similar" ou "referência" (String)
- **Forma Farmacêutica**: Lista de formas (comprimido, gotas, etc.)
- **Laboratórios**: Lista com informações completas dos fabricantes
- **Composição**: Substâncias ativas do medicamento
- **Dosagem**: Informações de uso e administração
- **Dose Máxima**: Limites seguros de dosagem
- **Indicações**: Para que serve o medicamento
- **Contraindicações**: Quando não usar
- **Efeitos Colaterais**: Possíveis reações adversas
- **Prescrição**: Informações sobre receita médica

## 🏗️ Estrutura do Projeto

```
PharmaKey 2.0/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/
│   │       │   └── medicamentos.py      # Endpoints da API
│   │       ├── models/
│   │       │   └── medicamento.py       # Modelos de dados
│   │       ├── schemas/
│   │       │   └── medicamento_schema.py # Schemas Pydantic
│   │       └── services/
│   │           └── medicamento_service.py # Lógica de negócio
│   └── main.py                         # Aplicação principal
├── frontend/                           # Interface web
│   ├── index.html                      # Página principal
│   ├── style.css                       # Estilos
│   ├── script.js                       # JavaScript
│   └── README.md                       # Documentação do frontend
├── tests/
│   └── test_medicamento.py             # Testes unitários
├── run_server.py                       # Script para executar o servidor
├── requirements.txt                    # Dependências Python
├── Dockerfile                          # Container Docker
├── .gitignore                          # Arquivos ignorados pelo Git
└── README.md                           # Documentação principal
```

## 🚀 Instalação e Execução

### Pré-requisitos

- Python 3.11+
- pip

### Instalação Local

1. **Clone o repositório**
```bash
git clone <repository-url>
cd med-api
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

3. **Instale as dependências**
```bash
# Windows
py -m pip install -r requirements.txt

# Linux/Mac
pip install -r requirements.txt
```

4. **Configure a IA (Opcional)**
```bash
# Crie um arquivo .env na raiz do projeto
# Para OpenAI:
OPENAI_API_KEY=sua_chave_openai_aqui

# Para Groq (gratuito):
GROQ_API_KEY=gsk_sua_chave_groq_aqui
AI_MODEL=llama-3.1-70b-versatile
AI_TEMPERATURE=0.1
AI_MAX_TOKENS=1500
```

**💡 Dica:** Se não configurar a IA, a API funcionará com dados simulados para desenvolvimento e testes.

5. **Execute a aplicação**
```bash
# Usando o script auxiliar (recomendado)
py run_server.py

# Ou diretamente com uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

5. **Acesse a documentação**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- API: http://localhost:8000

### Execução com Docker

1. **Build da imagem**
```bash
docker build -t pharmakey-api .
```

2. **Execute o container**
```bash
docker run -p 8000:8000 pharmakey-api
```

### Docker Compose (Opcional)

```yaml
version: '3.8'
services:
  pharmakey-api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - PORT=8000
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

## 📖 Uso da API

### Exemplos de Requisições

#### 1. Buscar Medicamento

```bash
# Buscar paracetamol
curl -X GET "http://localhost:8000/api/v1/medicamentos/paracetamol"
```

**Resposta:**
```json
{
  "nome": "Paracetamol",
  "tipo": "genérico",
  "forma_farmaceutica": ["comprimido", "gotas", "xarope"],
  "laboratorios": [
    {
      "nome_lab": "EMS",
      "ativo": true,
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
  "indicacoes": ["Dor leve a moderada", "Febre", "Cefaleia"],
  "contraindicacoes": ["Hipersensibilidade ao paracetamol"],
  "efeitos_colaterais": ["Náusea (raro)", "Reações alérgicas"],
  "prescricao": {
    "necessaria": false,
    "tipo": "Medicamento Isento de Prescrição",
    "vias": "1 via",
    "observacoes": "Medicamento de venda livre"
  }
}
```

#### 2. Validar Medicamento

```bash
curl -X GET "http://localhost:8000/api/v1/medicamentos/validar/paracetamol"
```

**Resposta:**
```json
{
  "exists": true,
  "name": "paracetamol",
  "message": "Medicamento 'paracetamol' encontrado"
}
```

#### 3. Listar Medicamentos

```bash
curl -X GET "http://localhost:8000/api/v1/medicamentos/"
```

**Resposta:**
```json
{
  "medicamentos": ["paracetamol", "amoxicilina", "dipirona", "ibuprofeno"],
  "total": 4,
  "message": "Lista de medicamentos disponíveis na base de dados"
}
```

#### 4. Tratamento de Erros

```bash
curl -X GET "http://localhost:8000/api/v1/medicamentos/medicamento_inexistente"
```

**Resposta (404):**
```json
{
  "detail": "Medicamento 'medicamento_inexistente' não encontrado na base de dados",
  "error_code": "MEDICATION_NOT_FOUND",
  "suggestions": [
    "Verifique a grafia do nome do medicamento",
    "Tente usar apenas o princípio ativo",
    "Consulte a lista de medicamentos disponíveis"
  ]
}
```

## 🧪 Testes

### Executar Testes

```bash
# Todos os testes
pytest

# Testes com verbosidade
pytest -v

# Testes com cobertura
pytest --cov=app

# Testes específicos
pytest tests/test_medicamento.py::TestMedicamentoAPI::test_buscar_medicamento_paracetamol
```

### Cobertura de Testes

Os testes cobrem:
- ✅ Endpoints da API
- ✅ Validação de dados
- ✅ Tratamento de erros
- ✅ Modelos de dados
- ✅ Serviços de negócio
- ✅ Casos extremos

## 🔧 Configuração

### Variáveis de Ambiente

| Variável | Descrição | Padrão |
|----------|-----------|--------|
| `PORT` | Porta do servidor | 8000 |
| `LOG_LEVEL` | Nível de log | info |

### Configuração de Produção

```bash
# Variáveis recomendadas para produção
export PORT=8000
export LOG_LEVEL=warning
export WORKERS=4
```

## 🛡️ Segurança

### Implementações de Segurança

- **Validação de Entrada**: Todos os dados são validados com Pydantic
- **Container Não-Root**: Docker executa com usuário não-privilegiado
- **CORS**: Configuração adequada para produção
- **Rate Limiting**: Pode ser implementado com middleware adicional
- **Headers de Segurança**: Configuráveis via middleware

### Recomendações

- Configure CORS adequadamente para produção
- Implemente rate limiting
- Use HTTPS em produção
- Configure logs adequadamente
- Monitore health checks

## 📊 Monitoramento

### Health Check

```bash
curl -X GET "http://localhost:8000/health"
```

### Logs

A aplicação gera logs estruturados com:
- Timestamp das requisições
- IP do cliente
- Método e URL
- Status code da resposta
- Tempo de processamento
- Erros e exceções

### Métricas

Para produção, recomenda-se integrar:
- Prometheus + Grafana
- ELK Stack para logs
- APM tools (New Relic, DataDog)

## 🤖 Integração com Inteligência Artificial

### Funcionamento da IA

A API utiliza **OpenAI GPT-4** para buscar informações de medicamentos de forma dinâmica e inteligente:

1. **Consulta Estruturada**: A IA recebe prompts estruturados com formato JSON específico
2. **Dados Reais**: Retorna informações baseadas em conhecimento farmacológico real
3. **Validação Automática**: Valida e estrutura os dados retornados pela IA
4. **Fallback Inteligente**: Usa dados simulados quando a IA não está disponível

### Configuração da IA

```bash
# 1. Obtenha sua chave da OpenAI em: https://platform.openai.com/api-keys
# 2. Configure no arquivo .env:
OPENAI_API_KEY=sk-proj-your-api-key-here
AI_MODEL=gpt-4
AI_TEMPERATURE=0.1
AI_MAX_TOKENS=2000
```

### Prompt da IA

A IA recebe prompts estruturados que solicitam informações específicas:

```python
# Exemplo de prompt enviado para a IA
f"""
Forneça informações completas sobre o medicamento "{nome}" no seguinte formato JSON:
{
    "nome": "Nome oficial do medicamento",
    "tipo": "genérico|similar|referência",
    "forma_farmaceutica": ["comprimido", "cápsula", "etc"],
    "laboratorios": [...],
    "composicao": "Composição química completa",
    // ... estrutura completa
}
"""
```

### Vantagens da Abordagem com IA

- **Dados Sempre Atualizados**: IA tem conhecimento sobre medicamentos atuais
- **Informações Abrangentes**: Busca dados de múltiplas fontes farmacológicas
- **Estruturação Automática**: Retorna dados no formato exato da API
- **Flexibilidade**: Pode consultar medicamentos de qualquer país
- **Precisão**: Utiliza conhecimento especializado em farmacologia

### Modo Fallback

Quando a IA não está disponível, a API utiliza:
- Base de dados simulada com medicamentos comuns
- Estrutura idêntica de resposta
- Logs informativos sobre o modo operacional

## 🚀 Deploy

### Deploy Local

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Deploy com Docker

```bash
docker run -p 8000:8000 pharmakey-api
```

### Deploy em Cloud

A aplicação está pronta para deploy em:
- AWS (EC2, ECS, Lambda)
- Google Cloud Platform
- Azure
- Heroku
- DigitalOcean

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

### Guidelines

- Siga o padrão de código existente
- Adicione testes para novas funcionalidades
- Atualize a documentação conforme necessário
- Mantenha commits atômicos e descritivos

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 📞 Suporte

- **Email**: support@pharmakey.com
- **Issues**: [GitHub Issues](https://github.com/seu-usuario/pharmakey-api/issues)
- **Documentação**: [Swagger UI](http://localhost:8000/docs)

## 🔮 Roadmap

### Próximas Funcionalidades

- [ ] Integração com APIs externas reais
- [ ] Autenticação e autorização
- [ ] Cache com Redis
- [ ] Banco de dados PostgreSQL
- [ ] Rate limiting
- [ ] Métricas e monitoramento
- [ ] Versionamento da API
- [ ] Websockets para atualizações em tempo real
- [ ] Busca fuzzy e autocomplete
- [ ] Histórico de consultas

---

**PharmaKey API 2.0** - Desenvolvido com ❤️ e FastAPI

## 🎯 YOLO Update
Esta é uma atualização YOLO (You Only Live Once) - implementando melhorias rápidas e eficazes! 🚀