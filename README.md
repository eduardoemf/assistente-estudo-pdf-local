# Assistente de Estudo PDF Local

Este projeto é um **assistente inteligente para estudo de PDFs**, que utiliza IA generativa para responder perguntas sobre o conteúdo de documentos, tudo de forma **local** e **privada**. Ideal para estudantes, pesquisadores e profissionais que desejam extrair rapidamente informações de textos técnicos, acadêmicos ou livros.

## 🚀 Funcionalidades

- Carregamento e indexação de arquivos PDF.
- Divisão automática do texto em chunks para melhor performance.
- Busca semântica baseada em embeddings locais (Ollama) ou OpenAI.
- Respostas precisas via modelos de linguagem (LLMs).
- Persistência de base vetorial para consultas rápidas.
- Fácil configuração e uso.

## 🛠️ Tecnologias Utilizadas

- [LangChain](https://github.com/langchain-ai/langchain)
- [Ollama](https://ollama.com/)
- [OpenAI](https://openai.com/)
- [ChromaDB](https://www.trychroma.com/)
- [FAISS](https://github.com/facebookresearch/faiss)
- [PyPDF](https://github.com/py-pdf/pypdf)
- Python 3.10+

## 📦 Instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/assistente-estudo-pdf-local.git
   cd assistente-estudo-pdf-local
   ```

2. **Crie um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # ou .venv\Scripts\activate no Windows
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure o Ollama (para uso local):**
   - Instale o Ollama conforme [documentação oficial](https://ollama.com/download).
   - Baixe o modelo desejado, por exemplo:
     ```bash
     ollama pull llama3
     ```

5. **Adicione seus PDFs na pasta `pdfs/`.**

## ⚡ Uso

Edite o arquivo `main.py` para apontar para o PDF desejado e execute:

```bash
python main.py
```

Exemplo de pergunta:
```python
pergunta = "Quais são os principais pontos do capítulo 2?"
```

A resposta será exibida no terminal.

## 🔄 Alternando entre modelos

- Para usar o modelo local (Ollama): mantenha `use_local=True`.
- Para usar o modelo da OpenAI (GPT-4o): altere para `use_local=False` e configure sua chave de API.

## 📚 Exemplos de Aplicação

- Resumos automáticos de capítulos.
- Busca de definições e conceitos em livros técnicos.
- Estudo guiado para provas e concursos.

## 📝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.

## 📧 Contato

- [LinkedIn](https://www.linkedin.com/in/eduardo-moura-feliciano/)
- Email: eduardomf.dev@gmail.com

