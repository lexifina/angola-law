O Governador, José de Lima Massano.
ANEXO I
Declaração a Enviar pelas Instituições Participantes do Fundo de Garantia de Depósitos
- As Instituições Financeiras Bancárias Participantes do Fundo de Garantia de Depósitos devem entregar, num envelope selado, uma declaração assinada pela administração da instituição, conforme o artigo 11.º do Aviso sobre o reporte ao Fundo de Garantia de Depósitos.
- A declaração mencionada no número anterior deve reproduzir o seguinte modelo:
«DECLARAÇÃO»
O ...(Banco)... declara que a informação contida no suporte electrónico, identificado com a referência (...), contém uma relação completa dos nomes dos depositantes desta instituição financeira com referência a //______, preparada de harmonia com o Aviso sobre o reporte ao Fundo de Garantia de Depósitos, bem como o Instrutivo sobre o formato do reporte ao Fundo de Garantia de Depósitos, com observância das disposições legais aplicáveis previstas no Aviso n.º 13/16, de 5 de Setembro, sobre Deveres de Informação no Âmbito dos Depósitos Bancários. Local e data Identificação da Instituição Financeira A Administração»
ANEXO II
Modelo de Dados e Ficheiros a Enviar pelas Instituições Participantes do Fundo de Garantia de Depósitos
- Modelo de Dados
As Instituições Participantes devem elaborar e manter nos seus sistemas de informação um modelo de dados no qual conste uma tabela com a seguinte informação:
- Este modelo de dados deve ser adoptado por cada depósito de que o depositante seja titular ou co-titular. Adicionalmente a Instituição Financeira deverá elaborar um documento no qual conste uma referência esquemática aos sistemas/tabelas fonte utilizados com vista ao preenchimento da tabela supra definida.
- Ficheiros que devem ser enviados ao Fundo:
Tendo como referência a informação definida na tabela apresentada no n.º 1, as Instituições Financeiras devem produzir dois ficheiros com as seguintes características:
2.1. Ficheiro com a lista de depositantes:
- Formato: texto;
- Extensão: txt;
- Caractere delimitador das colunas: : (ponto e vírgula) ou|(pipeline);
- Caractere identificador de campos de texto: “” (aspas);
- Na primeira linha devem constar os headers definidos na alínea g);
- Nas restantes linhas deverá constar a informação relativa aos depositantes;
- Definição das colunas: Relativamente ao modelo de dados definido, este ficheiro pode ser interpretado como um agrupamento (group by) por território, exclusão/inclusão, enquadramento e depositante.
Notas:
- A escolha do caractere delimitador (face às hipóteses definidas) ficará a cargo da Instituição Financeira, sendo, no entanto, importante assegurar que o mesmo somente é utilizado para este fim e não também como texto vulgar.
- Caso a Instituição Financeira entenda que a inclusão de um campo com o número de cliente do depositante facilita a construção desta informação, o mesmo poderá ser adicionado na estrutura do modelo de dados após o campo «Enquadramento».
- O campo «Exclusão_Inclusão» terá como valores predefinidos «Excluído» ou «Incluído», dependendo de o depósito em causa estar ou não abrangido pela garantia do Fundo de acordo com os artigos 11.º e 12.º do Regulamento do Fundo.
- No campo «Enquadramento», os depósitos excluídos devem ser enquadrados de acordo com o artigo 12.º do Regulamento do Fundo. A título demonstrativo, para cada depósito excluído deverá ser indicada a alínea do n.º 1 aplicável (alíneas a) a d) do n.º 1 do artigo 12.º). Tomando como exemplo membros dos órgãos de administração ou fiscalização da Instituição Financeira, na tabela estes casos devem ser enquadrados de acordo com a alínea c) do n.º 1 do artigo 12.º) do Regulamento do Fundo. Os depósitos garantidos devem ser agregados por depositante, não existindo especial caracterização ao nível do enquadramento. Por opção, a Instituição Financeira poderá caracterizar os depositantes por pessoas singulares ou pessoas colectivas.
- Relativamente aos depósitos excluídos, o preenchimento dos campos «Garantia_XXX», «Garantia_Max», e «Total_Garantia» é facultativo.
- Relativamente ao campo «tipo de documento» devem ser apenas considerados documentos oficiais (por exemplo, passaporte e/ou bilhete de identidade), sendo que a Instituição Financeira deverá identificar todos os seus depositantes pelo número de identificação fiscal.
- No que se refere ao campo «Parte_Imputável_Saldo» na ausência de disposição legal em contrário, presumir-se-á que pertencem em partes iguais aos titulares os saldos das contas colectivas, conjuntas ou solidárias.
- No campo «Saldo_Imputável» e no âmbito das contas à ordem apenas deverá ser considerado o saldo disponível do depositante. O conceito de saldo disponível é o que consta do Aviso n.º 13/16 sobre Deveres de Informação no âmbito dos Depósitos Bancários.
- No campo «Juros» deverá ser apresentado o juro bruto. Caberá à entidade que efectivar o reembolso dos depósitos, calcular o juro líquido, reter o imposto devido e entregá-lo ao Estado.
- No campo «Indisponível» devem ser classificados os depósitos que estejam cativos ou suspensos ou em qualquer outra situação que impossibilite a sua disponibilidade.
- De notar que não cabe ao Fundo operar quaisquer compensações entre a instituição financeira e o depositante, sendo da responsabilidade daquela efectuar previamente quaisquer acertos desta natureza Os depósitos dados como penhor representam outro exemplo que também deverá ser objecto de acerto.
- No modelo de dados, existem campos para os quais apenas são expectáveis valores predefinidos. Para estes campos sugerem-se as seguintes terminologias:
Para o campo «Tipo_Documento» deverá ser considerada a seguinte relação:
2.2. Ficheiro com os totais por Território e Enquadramento:
- Formato: Excel;
- Extensão: xls;
- Estrutura do ficheiro:
- Pretende-se com este ficheiro que sejam apresentados os totais por território, exclusão/inclusão e enquadramento (group by território, exclusão/inclusão e enquadramento), conforme se segue:
Notas:
- Território no qual os depósitos estão contabilizados;
- Flag que indica se o depósito em questão está excluído ou incluído na garantia. A realização desta distinção deverá ter como base os artigos 11.º e 12.º do Regulamento do Fundo;
- Indicação da norma do artigo 12.º do Regulamento do Fundo aplicável ao depósito em questão;
- Total de depósitos por enquadramento;
- Total de juros por enquadramento;
- Total indisponível;
- Saldo Total por enquadramento e território (este campo representa a soma dos campos Total de Depósitos e Total de Juros);
- Parcela até XXX Kz por depositante;
- Remanescente até ao limite máximo da garantia a pagar pelo Fundo até 30 dias, prorrogáveis por mais 10 (dez) dias;
- Total do valor da garantia (soma dos campos parcela e remanescente);
- Montante do saldo agregado por depositante não abrangido pela garantia do Fundo (superior ao limite máximo da garantia);
- Número de depositantes por enquadramento.
- Exemplo Indicativo de Preenchimento do Modelo de Dados
No sentido de melhor explicitar o objectivo pretendido para o modelo de dados definido, apresenta-se na seguinte página um exemplo meramente indicativo e não exaustivo para todas as possíveis situações.
O Governador, José de Lima Massano.
