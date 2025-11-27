"""
Aplicação principal FastAPI - PharmaKey API 2.0
API para consulta de informações de medicamentos.
"""
teste

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exception_handlers import http_exception_handler
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging
import time
from contextlib import asynccontextmanager

from app.api.v1.endpoints.medicamentos import router as medicamentos_router

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerencia o ciclo de vida da aplicação."""
    # Startup
    logger.info("🚀 Iniciando PharmaKey API 2.0")
    logger.info("📋 Sistema de consulta de medicamentos ativo")
    yield
    # Shutdown
    logger.info("🛑 Encerrando PharmaKey API 2.0")


# Criação da aplicação FastAPI
app = FastAPI(
    title="PharmaKey API 2.0",
    description="""
    ## API para Consulta de Medicamentos 💊
    
    Esta API fornece informações detalhadas sobre medicamentos, incluindo:
    
    * **Informações Básicas**: Nome, tipo, forma farmacêutica
    * **Laboratórios**: Dados dos fabricantes
    * **Dosagem**: Instruções de uso e doses máximas
    * **Indicações**: Para que serve o medicamento
    * **Contraindicações**: Quando não usar
    * **Efeitos Colaterais**: Possíveis reações adversas
    * **Prescrição**: Informações sobre receita médica
    
    ### Funcionalidades
    
    * 🔍 **Busca por nome**: Consulte qualquer medicamento pelo nome
    * ✅ **Validação**: Verifique se um medicamento existe na base
    * 📋 **Listagem**: Veja todos os medicamentos disponíveis
    * 🛡️ **Segurança**: Validação completa de dados de entrada
    * 📚 **Documentação**: API totalmente documentada
    
    ### Fonte dos Dados
    
    Os dados são obtidos através de:
    * Base de dados interna otimizada
    * Consultas a APIs externas (OpenFDA, DrugBank)
    * Validação cruzada de informações
    """,
    version="2.0.0",
    contact={
        "name": "PharmaKey Support",
        "email": "support@pharmakey.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    lifespan=lifespan
)

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Middleware para logging de requisições
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Middleware para log de requisições."""
    start_time = time.time()
    
    # Log da requisição
    logger.info(f"📥 {request.method} {request.url} - Client: {request.client.host}")
    
    response = await call_next(request)
    
    # Log da resposta
    process_time = time.time() - start_time
    logger.info(
        f"📤 {request.method} {request.url} - "
        f"Status: {response.status_code} - "
        f"Time: {process_time:.4f}s"
    )
    
    return response


# Handler customizado para exceções HTTP
@app.exception_handler(StarletteHTTPException)
async def custom_http_exception_handler(request: Request, exc: StarletteHTTPException):
    """Handler customizado para exceções HTTP."""
    logger.error(f"❌ HTTP Exception: {exc.status_code} - {exc.detail}")
    
    # Se o detail já é um dict (nosso formato customizado), usar como está
    if isinstance(exc.detail, dict):
        return JSONResponse(
            status_code=exc.status_code,
            content=exc.detail
        )
    
    # Se é string simples, converter para nosso formato
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": str(exc.detail),
            "error_code": f"HTTP_{exc.status_code}",
            "status_code": exc.status_code
        }
    )


# Handler para exceções não capturadas
@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handler para exceções gerais."""
    logger.error(f"💥 Unhandled exception: {str(exc)}", exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Erro interno do servidor",
            "error_code": "INTERNAL_SERVER_ERROR",
            "status_code": 500
        }
    )


# Incluir routers
app.include_router(
    medicamentos_router,
    prefix="/api/v1",
    tags=["medicamentos"]
)


# Rota raiz
@app.get(
    "/",
    tags=["root"],
    summary="Página inicial da API",
    description="Retorna informações básicas sobre a API PharmaKey."
)
async def root():
    """Endpoint raiz com informações da API."""
    return {
        "message": "🎯 Bem-vindo à PharmaKey API 2.0",
        "description": "API para consulta de informações de medicamentos",
        "version": "2.0.0",
        "documentation": "/docs",
        "alternative_docs": "/redoc",
        "status": "🟢 Online",
        "endpoints": {
            "buscar_medicamento": "/api/v1/medicamentos/{nome}",
            "validar_medicamento": "/api/v1/medicamentos/validar/{nome}",
            "listar_medicamentos": "/api/v1/medicamentos/"
        }
    }


# Rota de health check
@app.get(
    "/health",
    tags=["monitoring"],
    summary="Health Check",
    description="Verifica se a API está funcionando corretamente."
)
async def health_check():
    """Endpoint para verificação de saúde da API."""
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "service": "PharmaKey API 2.0",
        "version": "2.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    
    logger.info("🚀 Iniciando servidor de desenvolvimento")
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
