// Configuração da API
const API_BASE_URL = 'http://127.0.0.1:8000/api/v1';

// Elementos DOM
const medicamentoInput = document.getElementById('medicamento-input');
const searchBtn = document.getElementById('search-btn');
const loading = document.getElementById('loading');
const errorMessage = document.getElementById('error-message');
const resultSection = document.getElementById('result-section');
const suggestionBtns = document.querySelectorAll('.suggestion-btn');

// Event Listeners
document.addEventListener('DOMContentLoaded', function() {
    // Busca ao clicar no botão
    searchBtn.addEventListener('click', buscarMedicamento);
    
    // Busca ao pressionar Enter
    medicamentoInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            buscarMedicamento();
        }
    });
    
    // Sugestões
    suggestionBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const medicamento = this.getAttribute('data-med');
            medicamentoInput.value = medicamento;
            buscarMedicamento();
        });
    });
    
    // Focus no input ao carregar
    medicamentoInput.focus();
});

// Função principal de busca
async function buscarMedicamento() {
    const medicamento = medicamentoInput.value.trim();
    
    if (!medicamento) {
        mostrarErro('Por favor, digite o nome de um medicamento.');
        return;
    }
    
    mostrarLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/medicamentos/${encodeURIComponent(medicamento)}`);
        const data = await response.json();
        
        if (response.ok) {
            mostrarResultado(data);
        } else {
            mostrarErro(data.detail || 'Medicamento não encontrado.');
        }
    } catch (error) {
        console.error('Erro na busca:', error);
        mostrarErro('Erro ao conectar com a API. Verifique se o servidor está rodando.');
    }
}

// Mostrar loading
function mostrarLoading() {
    esconderTodos();
    loading.classList.remove('hidden');
}

// Mostrar erro
function mostrarErro(mensagem) {
    esconderTodos();
    document.getElementById('error-text').textContent = mensagem;
    errorMessage.classList.remove('hidden');
}

// Mostrar resultado
function mostrarResultado(data) {
    esconderTodos();
    preencherDados(data);
    resultSection.classList.remove('hidden');
}

// Esconder todos os elementos
function esconderTodos() {
    loading.classList.add('hidden');
    errorMessage.classList.add('hidden');
    resultSection.classList.add('hidden');
}

// Preencher dados do medicamento
function preencherDados(data) {
    // Header
    document.getElementById('med-nome').textContent = data.nome;
    document.getElementById('med-tipo').textContent = data.tipo;
    document.getElementById('med-composicao').textContent = data.composicao;
    
    // Formas farmacêuticas
    preencherTags('med-formas', data.forma_farmaceutica);
    
    // Laboratórios
    preencherLaboratorios(data.laboratorios);
    
    // Dosagem
    document.getElementById('med-dosagem').textContent = data.dosagem.informacao;
    document.getElementById('med-dosagem-detalhes').textContent = data.dosagem.detalhes || '';
    
    // Dose máxima
    document.getElementById('med-dose-maxima').textContent = data.dose_maxima.informacao;
    document.getElementById('med-dose-maxima-detalhes').textContent = data.dose_maxima.detalhes || '';
    
    // Prescrição
    preencherPrescricao(data.prescricao);
    
    // Indicações
    preencherTags('med-indicacoes', data.indicacoes);
    
    // Contraindicações
    preencherTags('med-contraindicacoes', data.contraindicacoes);
    
    // Efeitos colaterais
    preencherTags('med-efeitos', data.efeitos_colaterais);
}

// Preencher tags
function preencherTags(elementId, items) {
    const container = document.getElementById(elementId);
    container.innerHTML = '';
    
    if (!items || items.length === 0) {
        container.innerHTML = '<span class="tag">Nenhuma informação disponível</span>';
        return;
    }
    
    items.forEach(item => {
        const tag = document.createElement('span');
        tag.className = 'tag';
        tag.textContent = item;
        container.appendChild(tag);
    });
}

// Preencher laboratórios
function preencherLaboratorios(laboratorios) {
    const container = document.getElementById('med-laboratorios');
    container.innerHTML = '';
    
    if (!laboratorios || laboratorios.length === 0) {
        container.innerHTML = '<div class="lab-item"><span>Nenhuma informação disponível</span></div>';
        return;
    }
    
    laboratorios.forEach(lab => {
        const labItem = document.createElement('div');
        labItem.className = 'lab-item';
        
        const labInfo = document.createElement('div');
        labInfo.innerHTML = `
            <div class="lab-name">${lab.nome_lab}</div>
            <div class="lab-details">${lab.pais}${lab.sede ? ` - ${lab.sede}` : ''}</div>
        `;
        
        const labStatus = document.createElement('span');
        labStatus.className = `lab-status ${lab.ativo ? 'active' : 'inactive'}`;
        labStatus.textContent = lab.ativo ? 'Ativo' : 'Inativo';
        
        labItem.appendChild(labInfo);
        labItem.appendChild(labStatus);
        container.appendChild(labItem);
    });
}

// Preencher informações de prescrição
function preencherPrescricao(prescricao) {
    // Status da prescrição
    const statusElement = document.getElementById('med-prescricao-necessaria');
    statusElement.className = `status-badge ${prescricao.necessaria ? 'required' : 'not-required'}`;
    statusElement.textContent = prescricao.necessaria ? 'Prescrição Obrigatória' : 'Venda Livre';
    
    // Tipo de receita
    document.getElementById('med-prescricao-tipo').textContent = prescricao.tipo;
    
    // Cor da receita
    const corElement = document.getElementById('med-cor-receita');
    corElement.textContent = formatarCorReceita(prescricao.cor_receita);
    corElement.className = `receita-${prescricao.cor_receita}`;
    
    // Número de vias
    document.getElementById('med-numero-vias').textContent = `${prescricao.numero_vias} via${prescricao.numero_vias > 1 ? 's' : ''}`;
    
    // Retenção
    document.getElementById('med-retencao').textContent = prescricao.retencao_receita ? 'Sim' : 'Não';
    
    // Observações
    document.getElementById('med-prescricao-obs').textContent = prescricao.observacoes;
}

// Formatar cor da receita
function formatarCorReceita(cor) {
    const cores = {
        'branca': 'Branca',
        'azul': 'Azul',
        'amarela': 'Amarela',
        'especial': 'Especial',
        'notificacao_a': 'Notificação A',
        'notificacao_b': 'Notificação B'
    };
    return cores[cor] || cor;
}

// Função para detectar se a API está disponível
async function verificarAPI() {
    try {
        const response = await fetch(`${API_BASE_URL.replace('/api/v1', '')}/health`);
        return response.ok;
    } catch (error) {
        return false;
    }
}

// Verificar API ao carregar a página
document.addEventListener('DOMContentLoaded', async function() {
    const apiDisponivel = await verificarAPI();
    if (!apiDisponivel) {
        mostrarErro('API não está disponível. Inicie o servidor com: py run_server.py');
    }
});

// Adicionar animações e efeitos
function adicionarEfeitoDigitacao() {
    let timeout;
    medicamentoInput.addEventListener('input', function() {
        clearTimeout(timeout);
        const value = this.value.trim();
        
        if (value.length > 2) {
            timeout = setTimeout(() => {
                // Aqui poderia adicionar sugestões automáticas
                console.log('Buscando sugestões para:', value);
            }, 500);
        }
    });
}

// Função para copiar informações
function copiarInformacoes() {
    const nome = document.getElementById('med-nome').textContent;
    const composicao = document.getElementById('med-composicao').textContent;
    const dosagem = document.getElementById('med-dosagem').textContent;
    
    const texto = `Medicamento: ${nome}\nComposição: ${composicao}\nDosagem: ${dosagem}`;
    
    navigator.clipboard.writeText(texto).then(() => {
        // Mostrar feedback de cópia
        console.log('Informações copiadas!');
    }).catch(err => {
        console.error('Erro ao copiar:', err);
    });
}

// Função para compartilhar
function compartilhar() {
    const nome = document.getElementById('med-nome').textContent;
    const url = `${window.location.origin}${window.location.pathname}?med=${encodeURIComponent(nome)}`;
    
    if (navigator.share) {
        navigator.share({
            title: `Informações sobre ${nome}`,
            text: `Consulte informações detalhadas sobre ${nome}`,
            url: url
        });
    } else {
        // Fallback: copiar URL
        navigator.clipboard.writeText(url);
        console.log('Link copiado!');
    }
}

// Verificar parâmetro de URL ao carregar
document.addEventListener('DOMContentLoaded', function() {
    const urlParams = new URLSearchParams(window.location.search);
    const medicamento = urlParams.get('med');
    
    if (medicamento) {
        medicamentoInput.value = medicamento;
        buscarMedicamento();
    }
});

// Adicionar atalhos de teclado
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + K para focar na busca
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        medicamentoInput.focus();
        medicamentoInput.select();
    }
    
    // Escape para limpar
    if (e.key === 'Escape') {
        medicamentoInput.value = '';
        esconderTodos();
        medicamentoInput.focus();
    }
});

// Analytics simples (opcional)
function registrarBusca(medicamento) {
    // Aqui você poderia enviar dados para analytics
    console.log('Busca realizada:', medicamento);
}

// Inicializar efeitos adicionais
adicionarEfeitoDigitacao();
