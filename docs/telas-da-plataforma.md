# Telas reais da plataforma Cauly (guia para vídeos)

Fonte: vídeo demo "roadshow v28" enviado pelo Diego em 27/10/2026 (aprovado por ele como representação fiel)
e as réplicas source-verified do Cauly Video Studio em `src/projects/cauly-university-roadshow/`
(`TourChrome.tsx`, `WhatsApp*.tsx`, `TourRegistration.tsx`, `TourHome.tsx`, `TourExams.tsx`, `TourClinical.tsx`,
`TourRecording.tsx`, `TourPrescription.tsx`, `TourCompletePlan.tsx`, `TourBusiness.tsx`, `TourCharges.tsx`).
Status de cada recurso: `skills/cauly-platform-content/references/product-map.md` daquele repositório.
A réplica em HTML deste repositório está em `templates/demo-plataforma/ui.js`.

Regra: rótulo, ordem de campo e botão saem daqui ou da réplica. Nada de memória. Dados são fictícios
(paciente Mariana Alves, nutri Camila Martins) e o vídeo leva a etiqueta "Demonstração com paciente fictícia".

## Identidade visual da interface

| Item | Valor |
|---|---|
| Fundo | `#FFFFFF`; superfícies `#FAFBF9`; painel de destaque `#F8F9F5` |
| Texto | ink `#21251F`, apagado `#777D72` |
| Primária (botões, aba ativa) | moss `#606A57`; fundo suave `#DDE3D7`; pílula `#EDF0E8` |
| Borda | `#E2E5DE`, raio 14 px nos cartões, 9-10 px em campos e botões |
| Fontes | Plus Jakarta Sans (UI), DM Serif Display (títulos: "Bom dia, Camila.", "6 de outubro", valores kcal, títulos de modal) |
| Ícones | lucide (traço fino) |
| Tela nativa | 1600×860, barra do navegador 36 px + cabeçalho do app 64 px |

## Moldura comum

- **Barra do navegador:** ← → ↻, endereço com cadeado (`app.cauly.co`, `app.cauly.co/atendimento`,
  `app.cauly.co/pacientes/mariana-alves`, `app.cauly.co/admin`, `app.cauly.co/financeiro/cobrancas?status=RECEIVED`),
  título da aba "Cauly" ou "Meu Negócio · Cauly".
- **Cabeçalho:** logo + "Cauly" em DM Serif; abas `Início · Atendimento · Agenda · Pacientes · Planner`
  (aba ativa com fundo `#F1F3EE`); à direita ajuda, sino, avatar "CM" e seta.
- **Menu da conta (avatar):** "Minha conta", Camila Martins / camila@exemplo.com, `Meu Negócio`, `Dados pessoais`,
  `Áreas de trabalho`, `Notificações`, `Sair`.
- **Modal:** fundo da tela esbranquiçado e desfocado, cartão branco com título em DM Serif 24 px, subtítulo cinza e X.
- **Toast:** canto inferior direito, ✓ moss + título em negrito + detalhe.

## 1. Atendimento (WhatsApp com a Cauly ao lado)

Status no product map: `conditional` (extensão da Cauly no WhatsApp Web). Use só este layout aprovado.

- **Trilho esquerdo:** avatar CM, conversas, chamadas, vídeo, **tarefas** (ícone de checklist), kanban; embaixo logo
  da Cauly e configurações.
- **Lista de conversas:** logo + "WhatsApp", busca "Pesquisar ou começar uma nova conversa", filtros `Tudo · Não lidas ·
  Favoritas`. Contatos: Mariana Alves, Ana Costa, Pedro Lima, Luiza Rocha, Bruno Silva, Carla Mendes, Ricardo Souza,
  Sandra Ferreira, Beatriz Vieira.
- **Conversa:** fundo `#EFEAE2`, bolhas brancas (recebidas) e `#D9FDD3` (enviadas, ✓✓ azul), selo "HOJE".
  Compositor: `+`, emoji, **calendário (Agendar consulta)**, campo "Digite uma mensagem", microfone/enviar.
- **Painel da Cauly à direita (461 px):**
  1. Contato novo: "Paciente não cadastrado / Este contato não está cadastrado no sistema." com
     `Cadastrar Paciente` e `Vincular paciente existente`.
  2. Formulário **Novo Paciente** ("Preencha os dados abaixo para cadastrar um novo paciente", seção
     "Informações Pessoais"): `Nome Completo *`, `Nome de preferência`, `E-mail`, `Telefone *`, `Data de Nascimento`
     (DD/MM/YYYY), `Sexo Biológico` (Masculino/Feminino/Outro), chave `Paciente estrangeiro (sem CPF)`, `CPF`,
     botão `Cadastrar Paciente` → "Cadastrando...".
  3. Vinculado: foto, nome, 24 anos, pílula `Paciente vinculado` ✓, Telefone, E-mail, "Última consulta: Nenhuma",
     "Próxima consulta: 6 out. 2026 às 10:00", "Paciente cadastrado com sucesso!".
- **Agendar pelo calendário do compositor:** modal `Agendar Consulta` ("Agendar uma consulta com Mariana Alves"),
  Visualização `Mês · Semana · Dia`, outubro de 2026 → modal `Nova Consulta` ("ter., 6 de out. 2026 às 10:00"):
  Paciente, Data 06/10/2026, Início 10:00, Fim 11:00, Local Online, Observações, `Cancelar` / `Salvar`.
  Toast "Consulta agendada / A consulta foi agendada com sucesso!".
- **Gerenciar Tarefas** (ícone de tarefas no trilho): Filtros, Responsável `Todos · Não atribuído · Camila Martins`,
  Jornada `Todas · Primeira consulta`, "2 tarefas": `Enviar resultados dos exames` (Enviar o PDF antes da primeira
  consulta.) e `Realizar pagamento` (Confirmar o pagamento da consulta.), cada uma com paciente, RESPONSÁVEL,
  PRAZO 06/10/2026, "Tipo: Pré-consulta".
- **PDF na conversa:** cartão `Exames_Mariana.pdf · 2 páginas · 76 KB · PDF` com botão de download.

Conversa fictícia (horários 09:14 a 09:24): "Oi, Camila! Vim pelo Instagram e queria saber mais sobre o seu
atendimento." / "Para seu cadastro, envie: Nome e preferência, e-mail e telefone, Nascimento, sexo biológico e CPF." /
dados (mariana@exemplo.com, +55 (11) 99999-0124, 07/05/2002, Feminino, 111.444.777-35) / "Quero marcar minha primeira
consulta no dia 6 de outubro, às 10h. Pode ser online?" / "Sim, Mariana! Confirmado para 6 de outubro, às 10h,
online." / "Mariana, antes da consulta, pode me enviar seus exames mais recentes em PDF?" / "Claro! Seguem meus
exames mais recentes."

## 2. Início

"SEGUNDA-FEIRA, 5 DE OUTUBRO", **Bom dia, Camila.** (DM Serif 44), caixa do assistente "Pergunte qualquer coisa ou
peça ajuda ao Cauly..." com `+ Ferramentas` e enviar; sugestões "Quais são minhas próximas consultas?" e "Quais
tarefas precisam da minha atenção?"; "RESUMO DO DIA": `Próximas consultas` (10h00 · 6 out. · Mariana Alves · Online) e
`Pendências` (2 tarefas pendentes). Não sugerir que o assistente decide nada clínico.

## 3. Ficha do paciente (Pacientes)

- **Resumo clínico** (coluna esquerda, 300 px): vazio "Nenhum contexto clínico gerado ainda" + `Gerar Contexto`
  ("Gerando..."); depois "Contexto do paciente" com Pré-atendimento, Exames recebidos, Exames revisados (20
  biomarcadores) e "Gerado agora"; após a consulta, "Contexto após a consulta" com Hábitos, Preferências, Tolerância
  alimentar, Alergias, Logística, Exames revisados e "Consulta de 40 minutos · transcrição salva". Botão ↻ atualiza.
- **Topo:** foto, Mariana Alves, 24 anos, `Portal ●`, `▶ Iniciar consulta`, `···`.
- **Abas (pílulas):** `Visão Geral · Prescrições · Diário · Exames · Antropometria · Arquivos`.
- **Visão Geral:** `Próxima consulta` (TERÇA-FEIRA, 6 de outubro, 10:00, Primeira consulta, `Ver detalhes`) → depois
  `Consultas anteriores` (Consulta finalizada, `Visualizar consulta`); `Formulários preenchidos` (Pré-consulta,
  5 out. 2026 · 09:30, `+ Enviar novo`); `Análise evolutiva` (`Ver antropometria`).
- **Formulário Pré-consulta (modal):** objetivo, dia a dia, atividade física, alergia (Amendoim), preferências.

## 4. Exames

Aba Exames: "Exames clínicos" → `+ Adicionar exame ▾` (`Enviar PDF` / `Entrada manual`) → seletor de arquivos
(Downloads, Exames_Mariana.pdf) → modal **Enviar exame** com etapas `Fila · Processando · Revisão IA`:
"ARQUIVOS PARA ENVIAR · 1", `Adicionar PDFs` / `Processar` → "Lendo seus exames..." com barra → "Revise antes de salvar"
(20 biomarcadores, colunas BIOMARCADOR · RESULTADO · REFERÊNCIA · STATUS, lápis para editar) → `Descartar` /
`Confirmar e salvar 20` → tabela "Resultados laboratoriais · 20 biomarcadores" (Tabela/Gráfico), cartão do PDF com
`Baixar`, toast "Exames salvos / 20 biomarcadores adicionados ao histórico". Dados em
`assets/demo/exam-biomarkers.json` (fictícios).

## 5. Consulta (painel de gravação)

`Iniciar consulta` abre o painel à direita (300 px) e estreita a área da ficha: nome, "6 out. 2026 · 10:00", 🎙
cronômetro, `Gravar` → `■ Finalizar` → "Finalizando...", onda sonora, abas `Notas · Transcrição`, falas com nome
(Camila / Mariana) e minuto, "Salvando transcrição..." → "Consulta finalizada · Transcrição salva no prontuário".
Nunca chamar de diagnóstico; o estado de gravação fica sempre visível.

## 6. Prescrições

- **Hub:** pílulas `Plano alimentar · Fórmulas · Suplementos · Orientações`, `Cálculo energético`,
  `+ Nova prescrição`, cartão "Plano alimentar inicial" (Rascunho/Ativo, `Editar`, `Ativar`).
- **Cálculo energético (modal, "Mariana Alves · Manual"):** 01 Paciente e antropometria (Adulto, Feminino, 24, 165,
  62, MLG), 02 Gasto energético (Protocolo: Harris-Benedict (1919) / **Mifflin-St Jeor (1990)** / Cunningham (1980);
  Fator: 1,20 Sedentário / 1,375 / **1,55 Moderadamente ativo** / 1,725), 03 Adicionais; painel TMB 1.370 kcal,
  GET 2.124 kcal, "META CALÓRICA DO PLANO" (cartão escuro), distribuição 20/50/30; `Reiniciar` / `Salvar`.
- **Plano alimentar (editor):** `← Voltar | Plano alimentar`, "Salvo agora", histórico, ★ modelos, exportar.
  Refeição "Café da manhã" 07:00, `Alimentos · Texto · Tabelas`, colunas Alimento / Qtd. / Medida / Peso / kcal,
  busca "Buscar alimento..." com resultado TACO, "Resumo nutricional" à direita. ★ abre "Modelos de planejamento"
  (`Planos · Refeições favoritas`, "Rotina prática: almoço, lanche e jantar"). Plano completo: 4 refeições.
- **Suplementos:** busca "Creatina monohidratada", modal `Editar Recomendação` (Posologia, Marcas Recomendadas,
  Fotos extras do Produto, Observações), toast "Recomendação salva".
- **Ativar prescrição para o paciente (modal):** seções com caixa (Plano alimentar 4 refeições, Fórmulas, Suplementos
  1 suplemento, Orientações), `Salvar e ativar prescrição`, toast "Prescrição ativada / Disponível no portal da paciente".

## 7. Portal do paciente (app)

Celular: "Seu acompanhamento", **Plano**, abas `Refeições · Fórmulas · Suplementos · Orientações`, "Plano alimentar
inicial", refeições em sanfona (alimento, medida, gramas), aba Suplementos com foto; barra `Início · Plano · Diário ·
Perfil`.

## 8. Meu Negócio (/admin)

Barra lateral "Clínica Camila Martins": `Painel de controle`; Perfil (Dados pessoais, Marca, Locais de atendimento);
Atendimento (Formulários, Jornada do paciente*, Modelos de transcrição, Extensão*); Clínica (Biomarcadores, Alimentos
e Receitas, Grupos de Equivalência, Meus Modelos); Financeiro (Dados Financeiros, Planos de Pagamento, Conta de
recebimentos*, Cobranças). *condicionais: não demonstrar como disponíveis.
- **Painel:** "Meu Negócio / Visão geral da sua clínica", Pacientes 42, Consultas 18, Resumo financeiro (A receber,
  Receitas, Despesas, Saldo), gráficos "Receitas e despesas" e "Evolução do saldo". Números de demonstração.
- **Cobranças:** Previsto / Pago / Pendente / Em atraso, "Cobranças de consultas", filtro de status (Todos os status,
  A receber, Pendentes, Em atraso, Pagas, Canceladas), linhas Mariana Alves, Ana Costa, Pedro Lima com "Paga".

## Fechamento usado na demo

"Seu próximo atendimento começa aqui." · `Teste o Cauly` · cauly.co (verificado: redireciona para www.cauly.co).
"Para estudantes e profissionais de Nutrição".
