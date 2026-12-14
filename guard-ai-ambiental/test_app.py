import os
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

import app


class AutenticarOperadorTests(unittest.TestCase):
    def test_entradas_com_aspas_sao_tratadas_como_valores(self):
        with tempfile.TemporaryDirectory() as diretorio:
            banco = os.path.join(diretorio, "monitoramento_ambiental.db")
            conexao = sqlite3.connect(banco)
            try:
                conexao.execute(
                    "CREATE TABLE operadores (usuario TEXT, senha TEXT)"
                )
            finally:
                conexao.close()

            conectar_sqlite = sqlite3.connect
            with patch(
                "app.sqlite3.connect",
                side_effect=lambda *_args, **_kwargs: conectar_sqlite(banco),
            ):
                resultado = app.autenticar_operador("operador'", "senha'")

            self.assertIsNone(resultado)


if __name__ == "__main__":
    unittest.main()
