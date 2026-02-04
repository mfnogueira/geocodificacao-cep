"""
Script principal - orquestra o fluxo completo de geocodificação.

Uso:
    python -m src.main

    ou

    python src/main.py
"""

from pathlib import Path

from .data_loader import carregar_ceps_excel
from .geocoding import geocodificar_dataframe
from .visualization import criar_mapa_interativo, salvar_mapa_html
from .config import BATCH_SIZE, SLEEP_TIME


def main():
    """Executa o fluxo completo de geocodificação de CEPs."""

    # Caminhos
    projeto_dir = Path(__file__).parent.parent
    arquivo_entrada = projeto_dir / "data" / "input" / "ceps_sp_completos.xlsx"
    arquivo_saida_mapa = projeto_dir / "outputs" / "maps" / "mapa_ceps.html"
    arquivo_saida_dados = projeto_dir / "data" / "output" / "ceps_geocodificados.xlsx"

    print("=" * 50)
    print("Geocodificação de CEPs")
    print("=" * 50)

    # 1. Carregar dados
    print(f"\n[1/4] Carregando dados de: {arquivo_entrada}")
    df = carregar_ceps_excel(arquivo_entrada)
    print(f"      {len(df)} CEPs encontrados")

    # 2. Geocodificar
    print(f"\n[2/4] Geocodificando CEPs (lotes de {BATCH_SIZE})...")
    df_geo = geocodificar_dataframe(
        df,
        batch_size=BATCH_SIZE,
        sleep_time=SLEEP_TIME
    )

    # Estatísticas
    sucesso = df_geo["latitude"].notna().sum()
    print(f"      {sucesso}/{len(df_geo)} CEPs geocodificados com sucesso")

    # 3. Salvar dados processados
    print(f"\n[3/4] Salvando dados em: {arquivo_saida_dados}")
    arquivo_saida_dados.parent.mkdir(parents=True, exist_ok=True)
    df_geo.to_excel(arquivo_saida_dados, index=False)

    # 4. Gerar mapa
    print(f"\n[4/4] Gerando mapa em: {arquivo_saida_mapa}")
    df_valido = df_geo.dropna(subset=["latitude", "longitude"])

    if not df_valido.empty:
        fig = criar_mapa_interativo(
            df_valido,
            titulo="CEPs geocodificados – Estado de São Paulo"
        )
        arquivo_saida_mapa.parent.mkdir(parents=True, exist_ok=True)
        salvar_mapa_html(fig, str(arquivo_saida_mapa))
    else:
        print("      Nenhum CEP válido para gerar mapa")

    print("\n" + "=" * 50)
    print("Processamento concluído!")
    print("=" * 50)

    return df_geo


if __name__ == "__main__":
    main()
