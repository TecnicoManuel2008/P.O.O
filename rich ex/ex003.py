from rich import print
from rich.table import Table
from rich.box import ASCII

tabela = Table(title="[on black]Tabela de precos[/]", box=ASCII)

tabela.add_column("Nome", justify='right', style="red")
tabela.add_column("Preco", justify="center", style="blue")

tabela.add_row("Lapis", "R$1.56")
tabela.add_row("Borracha", "R$5.00")


print(tabela)
