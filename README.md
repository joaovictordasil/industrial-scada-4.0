
# 🏭 Industrial SCADA 4.0

### Sistema Supervisório Industrial | Automação Industrial, TI e TO

![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Node-RED](https://img.shields.io/badge/Node--RED-8F0000?logo=nodered)
![Modbus](https://img.shields.io/badge/Modbus-TCP-blue)
![Industry](https://img.shields.io/badge/Industry-4.0-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 📌 Sobre o projeto

O Industrial SCADA 4.0 é um projeto de desenvolvimento de um sistema supervisório inteligente para monitoramento, controle e análise de uma linha de produção de bebidas em ambiente simulado.

O projeto tem como objetivo integrar Tecnologia da Informação (TI) e Tecnologia Operacional (TO), aplicando conceitos de Automação Industrial, Instrumentação, Internet das Coisas Industrial (IIoT), Engenharia de Software e Indústria 4.0.

## 🎯 Objetivos

- Monitorar variáveis industriais em tempo real.
- Controlar sensores e atuadores simulados.
- Implementar comunicação industrial via Modbus TCP.
- Desenvolver uma interface supervisória SCADA.
- Gerenciar alarmes e falhas operacionais.
- Armazenar e analisar dados industriais.
- Calcular indicadores de eficiência produtiva (OEE).
- Aplicar conceitos de cibersegurança industrial.
- Implementar testes automatizados.
- Explorar técnicas de manutenção preditiva.

## 🏭 Processo industrial

A linha de produção simulada será composta por quatro estações:

| Estação | Processo |
|---|---|
| 01 | Armazenamento de líquido |
| 02 | Bombeamento e transferência |
| 03 | Envase automático |
| 04 | Transporte e contagem de garrafas |

## ⚙️ Arquitetura planejada

```mermaid
flowchart TD
    A[Sensores e Atuadores Simulados]
    B[Controlador Industrial - CLP]
    C[Modbus TCP]
    D[Node-RED - SCADA]
    E[MQTT - IIoT]
    F[FastAPI - API REST]
    G[(PostgreSQL)]
    H[Dashboard Industrial]
    I[Analise de Dados e OEE]
    J[Deteccao de Anomalias]

    A <--> B
    B <--> C
    C <--> D
    D --> E
    D <--> H
    E --> F
    F <--> G
    G --> I
    G --> J
```

## 💻 Tecnologias planejadas

| Tecnologia | Aplicação |
|---|---|
| Python | Simulação e processamento de dados |
| CODESYS | Programação de CLP |
| Ladder | Lógica de controle industrial |
| Modbus TCP | Comunicação industrial |
| Node-RED | Sistema supervisório |
| FlowFuse Dashboard | Interface gráfica |
| MQTT | Comunicação IIoT |
| FastAPI | Desenvolvimento de API REST |
| PostgreSQL | Armazenamento de dados |
| Pandas | Análise de dados industriais |
| Scikit-learn | Detecção experimental de anomalias |
| Robot Framework | Testes automatizados |
| Docker | Conteinerização |
| GitHub Actions | Integração contínua |
| Git e GitHub | Controle de versão |

## 🔧 Instrumentação industrial

| TAG | Instrumento | Unidade |
|---|---|---|
| TT-101 | Transmissor de temperatura | °C |
| LT-101 | Transmissor de nível | % |
| PT-101 | Transmissor de pressão | bar |
| FT-101 | Transmissor de vazão | L/min |
| M-101 | Motor da esteira | RPM |
| B-101 | Bomba de transferência | ON/OFF |
| XV-101 | Válvula de envase | Aberta/Fechada |
| PE-101 | Sensor fotoelétrico | Digital |
| CNT-101 | Contador de produção | Unidades |
| VT-101 | Transmissor de vibração | mm/s |

## 📊 Funcionalidades planejadas

- Monitoramento em tempo real.
- Controle manual e automático.
- Interface gráfica industrial.
- Histórico de eventos e alarmes.
- Indicadores de produtividade.
- Indicadores OEE.
- Monitoramento de temperatura e vibração.
- Detecção de anomalias.
- Controle de acesso por perfil.
- Registro de auditoria.
- Monitoramento responsivo.
- Integração entre sistemas industriais e corporativos.

## 🔒 Segurança industrial

O projeto pretende aplicar conceitos de segurança na integração entre TI e TO, incluindo:

- Autenticação de usuários.
- Controle de permissões.
- Registro de ações operacionais.
- Tratamento de falhas de comunicação.
- Intertravamentos na lógica de controle.
- Separação lógica entre redes industriais e corporativas.

## 🧪 Qualidade de software

Serão desenvolvidos testes automatizados para validar:

- Comunicação industrial.
- Acionamento de equipamentos.
- Regras operacionais.
- Alarmes e falhas.
- API REST.
- Integridade dos dados.
- Permissões de acesso.

## 🗺️ Roadmap

- [x] Definição do projeto.
- [x] Levantamento inicial de requisitos.
- [x] Planejamento da arquitetura.
- [x] Mapeamento dos instrumentos industriais.
- [x] Criação do repositório.
- [ ] Documentação técnica detalhada.
- [ ] Configuração do ambiente.
- [ ] Simulação do processo industrial.
- [ ] Programação do controlador.
- [ ] Comunicação Modbus TCP.
- [ ] Desenvolvimento do SCADA.
- [ ] Banco de dados e API REST.
- [ ] Integração MQTT e IIoT.
- [ ] Indicadores OEE.
- [ ] Detecção experimental de anomalias.
- [ ] Segurança e controle de acesso.
- [ ] Testes automatizados e CI/CD.
- [ ] Conteinerização com Docker.
- [ ] Documentação final e demonstração.

## ⚠️ Aviso

Este projeto possui finalidade educacional e de portfólio profissional.

O ambiente inicial será totalmente simulado. As regras de controle, limites operacionais e modelos de análise não possuem certificação para aplicação em processos industriais reais.

## 👨‍💻 Desenvolvedor

**João Silva**

- Análise e Desenvolvimento de Sistemas
- Técnico em Automação Industrial — SENAI (em formação)
- Qualidade e Automação de Software
- Tecnologia da Informação e Tecnologia Operacional

GitHub: https://github.com/joaovictordasil

## 📄 Licença

Este projeto está licenciado sob a licença MIT.

---

**Conectando tecnologia, automação e inovação para a Indústria 4.0.**
