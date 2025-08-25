
[Versão em Inglês](ReadMe_en.md)
# Ferramenta de Avaliação de Triagem

Esta aplicação busca simplificar o processo de teste e avaliação de diferentes Modelos de Linguagem de Grande Porte (LLMs) para triagem de pacientes. 

Ela permite a experimentação com vários tipos de prompts e implementa uma espécie de validação cruzada para avaliar o desempenho dos modelos em cenários clínicos.

## Tecnologias Utilizadas

- **Python**: Toda a aplicação é construída em Python pela simplicidade e facilidade de uso.
- **Streamlit**: Fornece uma interface de usuário simples e direta.
- **Design Modular**: Cada módulo é responsável por uma tarefa específica:
  - Leitura das informações dos pacientes
  - Criação e armazenamento de prompts
  - Construção de prompts com dados dos pacientes
  - Execução de consultas aos LLMs
  - Avaliação do desempenho dos modelos

Esta versão incial da aplicação suporta apenas LLMs rodando localmente através do [Ollama](https://ollama.com).

*Nota: A aplicação foi projetada para fins de estudo e pode não ser escalável para uso em produção.*

## Instalação

1. Clone este repositório:
	```pwsh
	git clone https://github.com/LuizHRF/triage_assessment_tool.git
	```
2. Navegue até a pasta do projeto:
	```pwsh
	cd triage_assessment_tool
	```
3. Instale os pacotes Python necessários:
	```pwsh
	pip install -r requirements.txt
	```
*É necssário possuir o software [Ollama](https://ollama.com) instalado e rodando na máquina*

## Como Usar

1. **Faça upload dos dados dos pacientes**: Importe um arquivo CSV contendo as informações dos pacientes.
2. **Selecione os parâmetros**: Escolha as configurações desejadas para sua avaliação.
3. **Execute a função principal**: Inicie o processo de avaliação.
4. **Gerencie os prompts**: Visualize os prompts registrados ou crie novos conforme necessário.

### Inicialização

Para iniciar a aplicação, execute:
```pwsh
streamlit run Interface/Root.py
```

Em seguida, siga as instruções na interface web para fazer upload dos seus dados e iniciar a avaliação.

## Aviso

Esta ferramenta foi desenvolvida para estudo acadêmico, incluindo trabalho de conclusão de curso e projeto de iniciação científica.

[Versão em Inglês](ReadMe_en.md)