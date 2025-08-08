"""
Script para executar o servidor da API PharmaKey 2.0
Útil para desenvolvimento e testes rápidos.
"""

import sys
import os

# Adicionar o diretório atual ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    try:
        import uvicorn
        from app.main import app
        
        print("🚀 Iniciando PharmaKey API 2.0...")
        print("📋 Servidor será iniciado em: http://localhost:8000")
        print("📚 Documentação disponível em: http://localhost:8000/docs")
        print("🔄 Documentação alternativa: http://localhost:8000/redoc")
        print("\n💡 CONFIGURAÇÃO DA IA:")
        print("   Para usar IA real, configure OPENAI_API_KEY no arquivo .env")
        print("   Sem a chave, a API usará dados simulados")
        print("\n" + "="*50)
        
        uvicorn.run(
            "app.main:app",
            host="127.0.0.1",
            port=8000,
            reload=True,
            log_level="info"
        )
        
    except ImportError as e:
        print("❌ Erro: Dependências não instaladas!")
        print("📦 No Windows, execute: py -m pip install -r requirements.txt")
        print("📦 No Linux/Mac, execute: pip install -r requirements.txt")
        print(f"🔍 Erro específico: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"💥 Erro inesperado: {e}")
        sys.exit(1)
