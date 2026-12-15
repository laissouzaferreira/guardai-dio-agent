# Fundamentos de Segurança — GuardAI

- **Ativo:** informação, sistema ou recurso a proteger.
- **Vulnerabilidade:** fraqueza que pode ser explorada.
- **Ameaça:** evento ou agente com potencial de causar dano.
- **Risco:** possibilidade de uma ameaça explorar uma vulnerabilidade e causar impacto.
- **Confidencialidade:** informação acessível apenas a quem tem autorização.
- **Integridade:** informação correta e protegida contra alterações indevidas.
- **Disponibilidade:** informação e serviços acessíveis quando necessários.
- **Probabilidade:** chance estimada de ocorrência, considerando exposição e controles.
- **Impacto:** consequência para pessoas, dados, serviços e organização.
- **Severidade:** classificação justificada do risco; não confundir estimativa qualitativa com pontuação CVSS.

## Boas práticas
Mínimo privilégio, MFA, atualizações, backups testados, inventário, registro e monitoramento de eventos, validação de entradas, consultas SQL parametrizadas, revisão de configurações e resposta a incidentes.

## SQL Injection — visão defensiva
Ocorre quando entradas não confiáveis são incorporadas à estrutura de uma consulta SQL. Para prevenir: consultas parametrizadas, privilégios mínimos de banco de dados, testes e revisão de código. Nunca tratar filtros de caracteres como substitutos da parametrização.
