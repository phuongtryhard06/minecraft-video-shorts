<div align="center">

[🇺🇸 EN](README.en.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [**🇧🇷 PT-BR**](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md)

# 🎬 3D Minecraft Video Director

**Transforme qualquer história, artigo ou premissa de jogo em vídeos curtos e cinemáticos virais de animação 3D do Minecraft.**

[![Estrelas no GitHub](https://img.shields.io/github/stars/kaomei/minecraft-video-director?style=flat-square)](https://github.com/kaomei/minecraft-video-director/stargazers)
![Licença MIT](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)

Comece com um tema, artigo ou roteiro. Orquestre automaticamente mundos de voxels 3D, rigging de personagens, enquadramento de câmeras, narração falada, efeitos sonoros nativos e legendas cinéticas em prompts prontos para produção.

**⚡ 100% Gratuito e de Código Aberto. Sem suítes de animação 3D caras, sem keyframes manuais, pronto em minutos.**

Otimizado para **YouTube Shorts (9:16 vertical)**, **TikTok**, **Instagram Reels** e **Widescreen Cinemático (16:9)** nos modelos modernos de difusão de vídeo por IA (Gemini Omni Flash, Sora, Runway Gen-3, Kling, Hailuo e Veo).

</div>

---

<table width="100%">
<tr>
<td width="33%" align="center">
<strong>Style M1 · Aventura Voxel Clássica</strong><br>
<em>Steve & Creeper canônicos / Cabana rústica no Overworld / Duelo sobre o ombro (OTS) / Luz solar intensa</em>
</td>
<td width="33%" align="center">
<strong>Style M2 · Comédia Expressiva de Personagens</strong><br>
<em>JJ & Gato Frajola / Membros flexíveis / Cabelo extrudado 3D / Zoom de impacto rápido / Legendas pop cinéticas</em>
</td>
<td width="33%" align="center">
<strong>Style M3 · Parábola de Ação Cyberpunk</strong><br>
<em>BatPunkGirl / Íris ciano brilhantes / Rifle de precisão de energia / Enquadramento holandês heroico / Chuva neon</em>
</td>
</tr>
</table>

<div align="center">

[Início Rápido](#início-rápido--instalação) · [Matriz de Estilos Visuais 3D](#matriz-de-estilos-visuais-3d) · [Arquitetura de Direção](#arquitetura-de-direção--recursos-principais) · [Contrato de Direção em Duas Fases](#contrato-de-fluxo-de-trabalho-em-duas-fases) · [Kit de Miniaturas & Publicação](#kit-de-miniaturas-3d-do-minecraft--publicação-de-alto-ctr) · [Perguntas Frequentes (FAQ)](#perguntas-frequentes-faq)

</div>

---

## 🌟 Visão Geral: O que é o 3D Minecraft Video Director?

O **3D Minecraft Video Director** é uma habilidade autônoma de direção com IA projetada para criadores de conteúdo, animadores e canais sem rosto (faceless) no YouTube. Em vez de lidar com a complexidade manual do Blender ou rigging cansativo, este diretor virtual funciona como sua equipe de filmagem completa.

Qualquer ideia inicial passa por um **Contrato de Fluxo de Trabalho em Duas Fases**:
1. **Fase A (Proposta de Storyboard do Diretor)**: Estrutura o arco narrativo com o Motor Heartbeat de 5 Etapas, fixa o DNA dos personagens, garante a continuidade da narração e planeja os ângulos de câmera em uma tabela de 9 colunas.
2. **Portão de Aprovação Explícita do Usuário**: A execução pausa obrigatoriamente até que você revise e confirme a proposta.
3. **Fase B (Prompts de Produção Autônomos de 5 Camadas)**: Gera prompts estruturados e completos para modelos de vídeo por IA (Gemini Omni Flash, Runway Gen-3, Sora, Kling, Hailuo), incluindo micro-tempos de ação (`[0–3s]`, `[3–7s]`, `[7–10s]`), áudio sincronizado e restrições negativas anti-defeitos.

---

<a id="matriz-de-estilos-visuais-3d"></a>
## 🎨 Matriz de Estilos Visuais 3D

| Dimensão | Style M1 · Aventura Voxel Clássica | Style M2 · Comédia Expressiva | Style M3 · Ação Cyberpunk |
|---|---|---|---|
| **Tom Narrativo** | Sobrevivência clássica, confronto com criaturas, defesa de base. | Humor pastelão, situações cotidianas de jogadores, travessuras de mascotes (estilo Maizen / Aphmau). | Ficção científica ágil, invasões táticas, conspirações de redstone. |
| **Heróis** | Steve canônico & Creeper. | JJ / garoto de suéter listrado & gato frajola. | BatPunkGirl (cabelo bicolor, jaqueta preta, camisa xadrez amarrada). |
| **Rigging** | Articulações rígidas a 90°, geometria cúbica autêntica 8×8×8. | Articulações suaves dobráveis, cabelo com relevo 3D (0,5–1,0 voxel). | Rig tático articulado, olhos ciano brilhantes, rifle de energia 3D. |
| **Mundo Voxel** | Grade rígida de 1 metro, toras de carvalho descascadas, pedregulhos com musgo. | Interior acolhedor, piso de carvalho polido, blocos de bolo e brinquedos. | Beco urbano cyberpunk, tijolos vermelhos rústicos, reflexos de asfalto molhado. |
| **Iluminação** | Estética Shaders, sol brilhante ou tochas aconchegantes com sombras nítidas. | Oclusão de ambiente suave de estúdio, luz quente suave, leve desfoque de fundo. | Alto contraste neon noir, brilho ciano refletido nos blocos molhados. |
| **Câmera Principal** | Sobre o Ombro (OTS) (lente 35mm, inclinação de 20°–25° para baixo). | Plano Médio de Comédia (50mm) + Zoom de impacto rápido de 4 quadros (85mm). | Plano Holandês Heroico em ângulo baixo (lente grande angular 24mm, 25°–35° para cima). |

---

<a id="arquitetura-de-direção--recursos-principais"></a>
## 📐 Arquitetura de Direção & Recursos Principais

### 1. Motor Heartbeat de Alta Retenção em 5 Etapas
- **Etapa 1 · Gancho de Ouro (0–3s)**: Crise imediata em plena ação ou som de impacto (chiado do Creeper `ssssss...`, vidro quebrando). Zero aberturas lentas.
- **Etapa 2 · Quebra de Expectativas (3–10s)**: A lógica clássica de sobrevivência do Minecraft falha surpreendentemente.
- **Etapa 3 · Caos Crescente (10–20s)**: A pressão se multiplica, reforços de criaturas aparecem ou armadilhas de redstone desmoronam.
- **Etapa 4 · Clímax Pastelão ou Tático (20–25s)**: O pico narrativo e o alívio dramático máximo.
- **Etapa 5 · Conclusão & Pergunta Interativa (25–30s)**: Provocação instigante para gerar debates na seção de comentários.

### 2. Formato Vertical 9:16 & Legendas Cinéticas
- Ideal para YouTube Shorts / TikTok / Reels com cortes e mudanças de ângulo a cada 1,5 a 2,5 segundos.
- Zona de segurança das legendas no terço superior (`y = 18%–30%`) para evitar sobreposição aos botões do aplicativo mobile.
- Tipografia ultra-grossa (**Lilita One** / **Montserrat Black**) com contorno preto sólido e animação de salto dinâmica.
- Diálogo falado rigorosamente delimitado em **18 a 25 palavras por clipe de 10 segundos**.

---

<a id="início-rápido--instalação"></a>
## 🚀 Início Rápido & Instalação

Passe esta instrução simples para o seu assistente de código IA (Codex, Claude Code, Cursor, Antigravity):

```text
Instale esta Skill para mim:
https://github.com/kaomei/minecraft-video-director

Após a instalação, leia o arquivo SKILL.md imediatamente.
Explique os estilos visuais 3D do Minecraft (M1, M2, M3), o fluxo de duas fases e o motor Heartbeat.
Pergunte pelo meu tema, formato de tela, duração e estilo desejado para começarmos.
```

---

<a id="kit-de-miniaturas-3d-do-minecraft--publicação-de-alto-ctr"></a>
## 🖼️ Kit de Miniaturas 3D do Minecraft & Publicação de Alto CTR

Após a Fase B, você recebe o pacote completo de lançamento:
1. **Prompt de Miniatura 3D** de alto contraste com expressões faciais 3D e iluminação volumétrica.
2. **5 Variações de Títulos com Alto CTR** baseadas em estruturas virais comprovadas.
3. **Descrição Otimizada & Banco de Tags SEO** com capítulos demarcados por tempo.
4. **Comentário Fixado para Engajamento** para impulsionar discussões no vídeo.
5. **Checklist de Qualidade Pré-Publicação** (zonas de segurança em celulares, legibilidade em 100px, precisão de voxels).

---

<a id="perguntas-frequentes-faq"></a>
## ❓ Perguntas Frequentes (FAQ)

### Q1: O 3D Minecraft Video Director é realmente gratuito?
**Sim.** Lançado sob a licença permissiva MIT, sem assinaturas nem custos ocultos.

### Q2: Como garantir que o personagem não mude de aparência entre as cenas da IA?
Por meio da **Trava de DNA de Rig do Personagem**, que repete em cada prompt as proporções de blocos, textura de roupas e detalhes únicos.

### Q3: Preciso saber usar o Blender ou ter um computador potente?
**Não.** Todo o processo de direção funciona por meio de prompts de IA estruturados em geradores na nuvem.

---

## 📄 Licença

Distribuído sob a **Licença MIT**. Consulte o arquivo `LICENSE` para mais detalhes.
Feito com dedicação para a comunidade global de criadores 3D do Minecraft.
