# Calculadora de Horas Trabalhadas

Script simples em Python para calcular o total de horas trabalhadas a partir dos registros de ponto do dia.
O projeto resolve um problema simples, a minha preguiça de calcular quantas horas eu trabalhei no dia.

## Como usar

1. Instale as dependências do projeto:

   ```bash
   pip install -r requirements.txt
   ```

2. (Só para a busca automática no EasyMOB) copie o `.env.example` para `.env` e preencha o código da empresa:

   ```
   empresa=SEU_CODIGO
   ```

   A busca automática também precisa do Google Chrome instalado.

3. Execute o script:

   ```bash
   python ponto.py
   ```

## Opções do menu

1. **Calcular horas trabalhadas**: cole os pontos do dia e veja o total trabalhado.
2. **Buscar horas trabalhadas automaticamente**: entra no EasyMOB e lista os pontos de hoje.
3. **Sugerir horário de saída**: informa os pontos já batidos e calcula a que horas sair para cumprir a meta. Se der Enter sem digitar a meta, usa 08:24.

Exemplo:

```
Insira os dados do ponto aqui:
> 08:00 12:00 13:15 17:39
```

## Observações

- Os horários podem estar em `h:mm`, `hh:mm` ou `hh:mm:ss`, e podem vir junto com datas (o texto copiado do sistema funciona).
- Os pontos são lidos na ordem digitada, em pares (entrada e saída).
- Se a saída for menor que a entrada, o período é considerado como passando da meia-noite.
- Se sobrar um ponto sem saída, o total mostra também o tempo contando até agora.
