# Fundamentos de segurança

Base de conhecimento usada pela skill `vulnerability-analysis`. Linguagem simples, de propósito.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza no sistema. Ex.: uma porta de casa sem tranca.
- **Ameaça:** algo ou alguém que pode explorar a fraqueza. Ex.: um ladrão.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, vezes o estrago que isso causa. Ex.: porta sem tranca numa rua movimentada, com joias dentro, é risco alto.

Sem vulnerabilidade, a ameaça não tem por onde entrar. Sem ameaça, a fraqueza fica parada. O risco aparece quando as duas se encontram e há algo valioso em jogo.

## Tríade CID (confidencialidade, integridade, disponibilidade)

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| Confidencialidade | Só quem deve vê, vê? | vazamento de senhas |
| Integridade | Os dados são confiáveis e não foram alterados? | alguém muda um saldo no banco |
| Disponibilidade | O sistema está de pé quando preciso? | site derrubado por ataque ou falha |

Ao avaliar impacto, diga qual pilar é afetado.

## Impacto, probabilidade e severidade

- **Impacto:** o tamanho do estrago se acontecer.
- **Probabilidade:** a chance de acontecer (exposição, facilidade, atenção de atacantes).
- **Severidade:** a combinação dos dois, que define a prioridade de correção.

Sempre use três níveis para impacto e probabilidade (baixo, médio, alto) e quatro para severidade (baixa, média, alta, crítica), para comparar casos.

## Referências úteis

- **OWASP Top 10:** lista das falhas mais comuns em aplicações web (ex.: A03 Injeção).
- **CWE:** catálogo de tipos de fraqueza (ex.: CWE-89, SQL Injection).
- **CVE:** identificador de uma vulnerabilidade pública específica.
- **MITRE ATT&CK:** catálogo de táticas e técnicas de atacantes (ex.: T1190 Exploit Public-Facing Application).
- **CVSS:** nota de 0 a 10 para a gravidade de uma CVE.

## Boas práticas

1. **Privilégio mínimo:** cada pessoa e serviço com só o acesso de que precisa.
2. **Defesa em camadas:** várias proteções, não uma só.
3. **Validar e tratar toda entrada** de usuário; nunca confiar no que vem de fora.
4. **Consultas parametrizadas** em vez de montar SQL juntando texto.
5. **Senhas com hash forte** (bcrypt, argon2), nunca em texto puro.
6. **Atualizar** sistema e dependências.
7. **Minimizar a superfície de ataque:** fechar portas e desligar serviços que não usa; SSH com chave, sem login de root por senha.
8. **Registrar logs** e revisar.
9. **Backups testados.**
10. **Segredos fora do código** (variáveis de ambiente, cofres de segredo).

## Ética e legalidade

Teste apenas o que é seu ou o que você tem autorização por escrito para testar. Invadir sistemas de terceiros é crime, mesmo "só para ver". Ambientes de laboratório próprios existem para isso.
