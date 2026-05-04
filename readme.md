# 💧 Sistema de Monitoramento de Reservatório de Água

Este é um sistema simples e prático desenvolvido em Python para o monitoramento do nível de água de um reservatório. O programa é executado diretamente no terminal e utiliza alertas visuais coloridos para indicar a situação atual do sistema, facilitando a tomada de decisões e a identificação de riscos.

O projeto foi desenvolvido como parte das atividades práticas do curso técnico em **Desenvolvimento de Sistemas** (Agenda 11), com foco no uso de funções, listas e na integração de bibliotecas de terceiros.

---

## 🚀 Funcionalidades

- **Monitoramento por Níveis:** Avaliação de 5 níveis de criticidade da água.
- **Alertas Visuais Coloridos:** Integração com a biblioteca `colorama` para destacar cada nível de risco com uma cor específica no terminal.
- **Estrutura Modular:** Código totalmente organizado em funções para facilitar a manutenção e leitura.
- **Restauração de Estilo:** Uso do recurso `RESET_ALL` para garantir que o terminal retorne ao padrão após a exibição das mensagens.

---

## 📊 Níveis do Reservatório

O sistema trabalha com a seguinte progressão de risco:

| Nível | Situação do Reservatório | Cor no Terminal |
|:---:|:---|:---|
| **1** | Muito baixo (crítico) | 🔴 Vermelho |
| **2** | Baixo | 🟡 Amarelo |
| **3** | Médio | 🟢 Verde |
| **4** | Alto | 🔵 Ciano |
| **5** | Muito alto (alerta) | 🔵 Azul |

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.x
- **Biblioteca de Terceiros:** [Colorama](https://pypi.org/project/colorama/)