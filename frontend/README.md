# 🌐 Frontend PharmaKey 2.0

Interface web moderna para consulta de medicamentos que consome a API PharmaKey 2.0.

## 🚀 **Características:**

- **Interface Moderna**: Design responsivo e intuitivo
- **Busca Inteligente**: Consulta medicamentos em tempo real
- **Informações Completas**: Mostra todos os dados da API
- **Cores de Receita**: Visual diferenciado para cada tipo
- **Responsivo**: Funciona perfeitamente em mobile e desktop
- **Sugestões**: Medicamentos pré-definidos para teste rápido

## 📋 **Funcionalidades:**

### **🔍 Busca:**
- Digite qualquer medicamento
- Sugestões rápidas (Paracetamol, Rivotril, Ritalina, etc.)
- Busca por Enter ou botão

### **📊 Informações Exibidas:**
- **Nome e Tipo** do medicamento
- **Composição** química
- **Formas farmacêuticas** disponíveis
- **Laboratórios** fabricantes
- **Dosagem** recomendada
- **Dose máxima** segura
- **Indicações** de uso
- **Contraindicações** importantes
- **Efeitos colaterais** possíveis
- **Prescrição médica**:
  - Se é necessária
  - Cor da receita
  - Número de vias
  - Retenção da receita

## 🎨 **Interface:**

### **Visual por Tipo de Informação:**
- 🟢 **Verde**: Indicações (coisas positivas)
- 🟡 **Amarelo**: Advertências (dose máxima, efeitos)
- 🔴 **Vermelho**: Contraindicações (cuidados)
- 🟣 **Roxo**: Prescrição médica

### **Cores de Receita:**
- **Branca**: Receitas comuns
- **Azul**: Medicamentos controlados
- **Amarela**: Antimicrobianos
- **Especial**: Receitas especiais

## 🛠️ **Como Usar:**

### **1. Pré-requisitos:**
- API PharmaKey rodando em `http://127.0.0.1:8001`
- Navegador moderno

### **2. Executar o Frontend:**

**Opção 1 - Servidor Python simples:**
```bash
cd frontend
py -m http.server 3000
```
Acesse: http://localhost:3000

**Opção 2 - Live Server (VS Code):**
- Instale extensão "Live Server"
- Clique direito em `index.html` > "Open with Live Server"

**Opção 3 - Navegador direto:**
- Abra `frontend/index.html` diretamente no navegador

### **3. Testar:**
1. Certifique-se que a API está rodando: `py run_server.py`
2. Abra o frontend
3. Digite um medicamento (ex: "paracetamol")
4. Veja as informações completas!

## 📱 **Recursos Adicionais:**

### **Atalhos de Teclado:**
- `Ctrl/Cmd + K`: Focar na busca
- `Enter`: Buscar
- `Escape`: Limpar busca

### **Funcionalidades Avançadas:**
- Verificação automática se API está online
- Tratamento de erros amigável
- Animações suaves
- Design responsivo

## 🌟 **Exemplos de Uso:**

### **Medicamentos para Testar:**
- **Paracetamol** - Medicamento livre
- **Rivotril** - Medicamento controlado (receita azul)
- **Ritalina** - Medicamento controlado
- **Amoxicilina** - Antibiótico (receita branca)
- **Dipirona** - Anti-inflamatório

### **Respostas Diferentes:**
- ✅ **Encontrado**: Mostra card completo
- ❌ **Não encontrado**: Mensagem de erro amigável
- ⏳ **Carregando**: Spinner durante consulta à IA

## 🔧 **Personalização:**

### **Alterar URL da API:**
Edite `script.js`, linha 2:
```javascript
const API_BASE_URL = 'http://localhost:8001/api/v1';
```

### **Adicionar Medicamentos nas Sugestões:**
Edite `index.html`, seção `.suggestions`:
```html
<button class="suggestion-btn" data-med="seu_medicamento">Seu Medicamento</button>
```

### **Mudar Cores:**
Edite `style.css`, seção `:root`:
```css
:root {
    --primary-color: #3b82f6;  /* Cor principal */
    --success-color: #10b981;  /* Verde */
    --warning-color: #f59e0b;  /* Amarelo */
    --danger-color: #ef4444;   /* Vermelho */
}
```

## 🚀 **Estrutura do Projeto:**

```
frontend/
├── index.html          # Página principal
├── style.css           # Estilos e design
├── script.js           # Lógica JavaScript
└── README.md           # Esta documentação
```

**Frontend totalmente funcional e pronto para uso!** 🎯
