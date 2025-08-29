# Gerenciador de Tarefas - CRUD Básico

Uma aplicação web completa para gerenciar tarefas com operações CRUD (Create, Read, Update, Delete) e interface moderna e responsiva.

## 📋 Funcionalidades

- ✅ **Criar tarefas** com título, descrição e status
- 📝 **Listar todas as tarefas** em uma interface organizada
- ✏️ **Editar tarefas** existentes
- 🔄 **Alternar status** entre pendente e concluída
- 🗑️ **Excluir tarefas** com confirmação
- 📱 **Interface responsiva** para desktop e mobile
- 💾 **Persistência** em banco de dados SQLite

## 🛠️ Tecnologias Utilizadas

### Backend
- **Flask** - Framework web Python
- **SQLAlchemy** - ORM para banco de dados
- **SQLite** - Banco de dados leve e eficiente
- **Flask-CORS** - Suporte a requisições cross-origin

### Frontend
- **HTML5** - Estrutura da página
- **CSS3** - Estilização moderna com gradientes e animações
- **JavaScript** - Interatividade e comunicação com API
- **Design responsivo** - Compatível com dispositivos móveis

## 🚀 Como Executar

### Pré-requisitos
- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Instalação e Execução

1. **Clone ou baixe o projeto**
   ```bash
   cd tarefas-crud
   ```

2. **Ative o ambiente virtual**
   ```bash
   source venv/bin/activate
   ```

3. **Instale as dependências** (se necessário)
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação**
   ```bash
   python src/main.py
   ```

5. **Acesse no navegador**
   ```
   http://localhost:5001
   ```

## 📡 API REST

A aplicação oferece uma API REST completa para gerenciar tarefas:

### Endpoints Disponíveis

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/api/tarefas` | Lista todas as tarefas |
| `POST` | `/api/tarefas` | Cria uma nova tarefa |
| `GET` | `/api/tarefas/{id}` | Obtém uma tarefa específica |
| `PUT` | `/api/tarefas/{id}` | Atualiza uma tarefa |
| `DELETE` | `/api/tarefas/{id}` | Remove uma tarefa |

### Estrutura dos Dados

```json
{
  "id": 1,
  "titulo": "Estudar programação",
  "descricao": "Dedicar 2 horas por dia para estudar conceitos de programação",
  "status": "pendente"
}
```

### Campos
- **id**: Identificador único (gerado automaticamente)
- **titulo**: Título da tarefa (obrigatório)
- **descricao**: Descrição detalhada (opcional)
- **status**: Status da tarefa (`"pendente"` ou `"concluida"`)

## 🎨 Interface do Usuário

### Características do Design
- **Gradiente moderno** em tons de azul e roxo
- **Cards com sombras** e efeitos hover
- **Botões interativos** com animações
- **Formulário intuitivo** com validação
- **Estados visuais** para tarefas concluídas
- **Mensagens de feedback** para ações do usuário

### Funcionalidades da Interface
- **Criação de tarefas** através de formulário
- **Listagem visual** com status colorido
- **Edição inline** com preenchimento automático
- **Alternância de status** com um clique
- **Exclusão segura** com confirmação
- **Atualização automática** da lista

## 📁 Estrutura do Projeto

```
tarefas-crud/
├── src/
│   ├── models/
│   │   └── tarefa.py          # Modelo de dados da tarefa
│   ├── routes/
│   │   └── tarefa.py          # Rotas da API REST
│   ├── static/
│   │   └── index.html         # Interface frontend
│   ├── database/
│   │   └── app.db            # Banco de dados SQLite
│   └── main.py               # Aplicação principal
├── venv/                     # Ambiente virtual Python
├── requirements.txt          # Dependências do projeto
└── README.md                # Documentação
```

## 🔧 Configuração

### Variáveis de Ambiente
- **HOST**: `0.0.0.0` (permite acesso externo)
- **PORT**: `5001` (porta do servidor)
- **DEBUG**: `True` (modo de desenvolvimento)

### Banco de Dados
- **Tipo**: SQLite
- **Localização**: `src/database/app.db`
- **Criação automática**: Sim, na primeira execução

## 🧪 Testes Realizados

### Funcionalidades Testadas
- ✅ Criação de tarefas
- ✅ Listagem de tarefas
- ✅ Edição de tarefas
- ✅ Alternância de status
- ✅ Exclusão de tarefas
- ✅ Validação de dados
- ✅ Interface responsiva
- ✅ Comunicação frontend-backend

### Cenários de Teste
- Criação de tarefa com todos os campos
- Criação de tarefa apenas com título
- Edição de título e descrição
- Mudança de status pendente → concluída
- Mudança de status concluída → pendente
- Exclusão com confirmação
- Validação de campos obrigatórios

## 🚀 Próximos Passos

### Melhorias Possíveis
- Autenticação de usuários
- Categorias de tarefas
- Datas de vencimento
- Filtros e busca
- Exportação de dados
- Notificações
- Modo escuro

### Deployment
- Configuração para produção
- Uso de PostgreSQL
- Deploy em serviços cloud
- Configuração de HTTPS

## 📝 Licença

Este projeto foi desenvolvido para fins educacionais e demonstração de conceitos de desenvolvimento web full-stack.

## 👨‍💻 Desenvolvido por

Manus AI - Assistente de desenvolvimento autônomo

---

**Nota**: Esta aplicação foi criada como demonstração de um sistema CRUD completo com Flask e JavaScript vanilla, seguindo boas práticas de desenvolvimento web.

