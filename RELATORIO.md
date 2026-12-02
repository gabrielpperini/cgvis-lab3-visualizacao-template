# Relatório

## Identificação

- **Nome**: Gabriel Prestes Perini
- **Cartão UFRGS:** 00334582

## Dados utilizados

1. **Palmer Penguins**: <https://allisonhorst.github.io/palmerpenguins/> (CSV: [visualizacao/dados/penguins.csv](visualizacao/dados/penguins.csv))
    * **Descrição curta**: medidas corporais (bico, nadadeira, massa) de 344 pinguins de três espécies do Arquipélago Palmer, na Antártida, coletadas entre 2007 e 2009.

## Código-fonte da visualização

- **Arquivo principal**: [visualizacao/plot.py](visualizacao/plot.py)
- **Arquivos complementares (se houver)**: [requirements.txt](requirements.txt), [visualizacao/dados/penguins.csv](visualizacao/dados/penguins.csv)

## Imagem da visualização gerada

![Visualização resultante](visualizacao/vis-pinguins.svg)

## Descrição da visualização

### Legenda (*caption*)

Gráfico de dispersão que relaciona o comprimento do bico (eixo horizontal) e a profundidade do bico (eixo vertical), ambos em mm, de 342 pinguins do Arquipélago Palmer, na Antártida. Cada ponto representa um pinguim e as cores indicam suas espécies: laranja para Adélie (n = 151), roxo para Barbicha/Chinstrap (n = 68) e verde-azulado para Gentoo (n = 123).  Os pontos possuem uma certa transparência para facilitar a visualização nos locais onde existe sobreposição.

A linha cinza tracejada representa a regressão linear considerando todos os pinguins, sem diferenciar as espécies, apresentando uma correlação negativa (r = −0,24). Já as linhas coloridas representa a regressão de cada espécie, considerando apenas o intervalo de comprimentos observado em cada uma. Os rótulos indicam a quantidade de pinguins e a correlação de cada grupo (r = +0,39, +0,65 e +0,64),  sem a necessidade de uma legenda separada.

### Conclusão demonstrada pela visualização

O gráfico mostra um caso do paradoxo de Simpson. Quando analisamos todos os pinguins juntos, temos a impressão de que quanto maior o comprimento do bico, menor é sua profundidade (r = −0,24). Porém, quando analisamos as espécies separadamente, percebemos que acontece o contrário. As três espécies apresenta uma correlação positiva, variando entre +0,39 e +0,65.

Isso acontece principalmente por causa das diferenças entre as espécies. Os pinguins Gentoo possuem bicos mais longos e rasos, enquanto os Adélie possuem bicos mais curtos e profundos.  Quando juntamos esses dados, a tendência acaba sendo invertida em relação ao que é observado em cada grupo.

Nesse caso, a espécie funciona como uma variável de confusão. Isso mostra que nem sempre analisar todos os dados juntos é a melhor opção, pois as diferenças entre os grupos pode influenciar diretamente no resultado da análise.
