# Relatório

> [!CAUTION]
>
> - Você <ins>**não**</ins> **pode utilizar ferramentas de IA para escrever este relatório**.

## Identificação

- **Nome**: Guilherme Guimarães Amaro da Silveira
- **Cartão UFRGS:** 587312

## Dados utilizados

> [!IMPORTANT]
>
> - Os dados utilizados devem ser informados como **links** para as fontes originais.
> - Se houver mais de um conjunto de dados, liste todos separadamente.
> - Para cada conjunto de dados, inclua também uma **descrição curta** explicando os dados.

1. **Dataset 1**: https://cirights.com/
   - **Descrição curta**: Maior dataset de direitos humanos no mundo. Contém amostras
     de índices de todos os direitos humanos reconhecidos internacionalmente para todos
     os países do mundo nos últimos 40 anos.

## Código-fonte da visualização

> [!IMPORTANT]
>
> - Indique abaixo onde está, dentro deste repositório, o código-fonte usado para gerar a visualização.

- **Arquivo principal**: plot_rights_lines.py
- **Arquivos complementares (se houver)**: cirights.csv

## Imagem da visualização gerada

> [!IMPORTANT]
>
> - Insira aqui uma imagem da visualização criada por você. Troque `imagem-da-visualizacao.png` pelo caminho correto do arquivo no repositório.
> - Se você criou alguma visualização interativa, então descreva aqui como acessá-la. Por exemplo, se for uma página HTML, coloque o link, ou se for uma visualização 3D, descreva como compilar e executar o código.

A visualização interativa é um arquivo html "self-contained". É preciso apenas abrir o arquivo em um navegador.
![Visualização interativa](vis-rights-interactive.html)

![Visualização resultante](vis-rights-lines.png)

## Descrição da visualização

### Legenda (_caption_)

> [!IMPORTANT]
>
> - Escreva um texto curto explicando como interpretar a visualização. Descreva os elementos visuais, eixos, cores, símbolos ou interações relevantes.
> - Este texto seria a legenda (_caption_) que acompanharia a figura em uma publicação, por exemplo.

Line graph da evolução dos índices globais de direitos humanos no período de 2005 a 2022. Cada linha
é a média de ~190 países do score de um direito humano. Os valores usam uma média móvel simples dos últimos
3 anos para aliviar mudanças curtas. Estão destacados os 4 direitos que mais pioraram nesse período.
A cor é usada para contrastar as linhas apenas.

### Conclusão demonstrada pela visualização

> [!IMPORTANT]
>
> - Escreva uma conclusão curta sobre os dados com base na visualização.
> - Explique qual insight, padrão ou tendência pode ser observado.

A visualização mostra que os direitos humanos que mais pioraram foram os direitos trabalhistas,
com uma tendência negativa consistente ao longo dos anos. Essa conclusão é surpreendente,
visto que o resultado esperado seria a melhoria dos direitos trabalhistas ao longo do tempo;
principalmente o trabalho infantil e a jornada de trabalho.
