# Ipê Papelaria | Triagem de pedidos

Protótipo para o SAC de uma papelaria virtual fictícia. O atendente registra uma queixa de entrega, produto ou cobrança e recebe uma ação explicada pelas evidências e pelas políticas simuladas da loja.

## Executar

Abra o terminal na pasta do projeto. Com Python 3.11, execute **python sistema.py**. Digite o número da opção e use 0 para uma informação desconhecida. Ao fim, digite s para outra consulta. O sistema usa apenas a biblioteca padrão. Para testar, execute **python -m unittest -v**.

## Demonstração

Digite **1, 2, 2, 1**. R02 identifica que o pedido está em transporte. R05 identifica que o prazo venceu. R09 combina essas conclusões com a resposta de que o pacote ainda não chegou e orienta acionar a transportadora. Troque a última resposta por 2 para obter a orientação de acompanhamento do rastreio. Use 0 na última pergunta para demonstrar insuficiência de dados.

## Conhecimento e inferência

O arquivo base.json contém perguntas, opções e 27 regras. Cada regra define premissas cumulativas e uma conclusão. R01–R06 derivam a etapa logística e a condição do prazo. R07–R15 resolvem questões de entrega. R16–R21 tratam ocorrências de produto e R22–R27 tratam cobranças.

Em sistema.py, inferir começa com as respostas disponíveis e acrescenta as conclusões das regras cujas premissas já constam na memória. As passagens se repetem até que nenhuma conclusão nova apareça. Cada regra tem uma saída fixa e cada fato entra na memória uma única vez, o que garante o término.

O dicionário provas associa cada fato derivado à primeira regra que o demonstrou. A função explicar parte da ação e percorre as premissas até as respostas originais. Uma resposta desconhecida deixa o fato ausente.

Os testes verificam 15 encaminhamentos, ordem de regras invertida, explicação, dados incompletos e opção inválida. Para mudar uma política, edite sua regra no JSON e rode os testes. O atendente deve conferir os registros reais antes de agir.