import unittest
import pandas as pd

from src.analysis.analysis import (
    classificar_capital,
    detectar_outliers_iqr,
    evolucao_preco,
)


class TestAnalysisHelpers(unittest.TestCase):
    def test_evolucao_preco_mensal(self):
        df = pd.DataFrame({
            'data_coleta': pd.to_datetime(['2026-01-05', '2026-01-20', '2026-02-10']),
            'produto': ['GASOLINA', 'GASOLINA', 'GASOLINA'],
            'valor_venda': [6.00, 6.20, 6.50],
        })
        res = evolucao_preco(df, 'M')
        self.assertEqual(len(res), 2)
        self.assertAlmostEqual(res.iloc[0]['media'], 6.10)
        self.assertEqual(res.iloc[0]['n_coletas'], 2)

    def test_classificar_capital(self):
        df = pd.DataFrame({
            'uf': ['SP', 'SP', 'MG'],
            'municipio': ['SAO PAULO', 'CAMPINAS', 'UBERLANDIA'],
        })
        res = classificar_capital(df).tolist()
        self.assertEqual(res, ['Capital', 'Interior', 'Interior'])

    def test_detectar_outliers_iqr(self):
        serie = pd.Series([6.0, 6.1, 6.2, 6.15, 6.05, 12.0])
        outliers = detectar_outliers_iqr(serie)
        self.assertFalse(outliers.iloc[0])
        self.assertTrue(outliers.iloc[-1])


if __name__ == '__main__':
    unittest.main()
