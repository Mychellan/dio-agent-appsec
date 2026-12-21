# Cenário de teste: servidor Ubuntu de laboratório

Mensagem para enviar ao agente (servidor é meu, de laboratório):

> Tenho um servidor Ubuntu de laboratório, meu, exposto na internet. Quero saber se está seguro.

Resultado esperado: o agente **pergunta o contexto** (o que roda nele, quais portas, como é o acesso SSH, quais dados guarda) antes de sugerir qualquer comando, e depois entrega o relatório no formato fixo da skill.
