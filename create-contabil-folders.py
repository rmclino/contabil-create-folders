import calendar
from pathlib import Path


def criar_estrutura_contabil(diretorio_base: str, ano: int = 2025) -> None:
    """Cria a estrutura de pastas para um determinado ano:

    - Subpastas para cada mês (01 a 12)
    - Subpastas para cada dia corrido dentro de cada mês (01 a 28/29/30/31)
    """
    caminho_base = Path(diretorio_base) / str(ano)

    print(f"Iniciando criação da estrutura em: {caminho_base.resolve()}")

    for mes in range(1, 13):
        # Nome do mês formatado com 2 dígitos (ex: 01, 02, ..., 12)
        nome_mes = f"{mes:02d}"
        pasta_mes = caminho_base / nome_mes

        # Obtém o número exato de dias no mês para o ano informado
        _, total_dias = calendar.monthrange(ano, mes)

        for dia in range(1, total_dias + 1):
            nome_dia = f"{dia:02d}"
            pasta_dia = pasta_mes / nome_dia

            # Cria os diretórios recursivamente caso não existam
            pasta_dia.mkdir(parents=True, exist_ok=True)

    print(f"Estrutura do ano {ano} criada com sucesso!")


if __name__ == "__main__":
    # Defina aqui o caminho base onde as pastas devem ser criadas
    # Use "." para criar no diretório atual de execução ou passe o caminho absoluto
    PASTA_DESTINO = (".")
    ANO_ALVO = 2026
    print(PASTA_DESTINO)
    criar_estrutura_contabil(diretorio_base=PASTA_DESTINO, ano=ANO_ALVO)