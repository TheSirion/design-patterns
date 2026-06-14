"""
Builder
=======

Intencao:
    Construir um objeto complexo passo a passo, mantendo o processo de montagem
    legivel e flexivel.

Exemplo:
    Um relatorio pode ter titulo, secoes, graficos e rodape. Em vez de passar
    muitos parametros para um construtor gigante, usamos um builder fluente.
"""


class Report:
    def __init__(self, title, sections, charts, footer):
        self.title = title
        self.sections = sections
        self.charts = charts
        self.footer = footer

    def render(self):
        print(f"# {self.title}")
        for section in self.sections:
            print(f"- Secao: {section}")
        for chart in self.charts:
            print(f"- Grafico: {chart}")
        print(f"Rodape: {self.footer}")


class ReportBuilder:
    def __init__(self):
        self.title = "Sem titulo"
        self.sections = []
        self.charts = []
        self.footer = ""

    def with_title(self, title):
        self.title = title
        return self

    def add_section(self, section):
        self.sections.append(section)
        return self

    def add_chart(self, chart):
        self.charts.append(chart)
        return self

    def with_footer(self, footer):
        self.footer = footer
        return self

    def build(self):
        return Report(self.title, self.sections, self.charts, self.footer)


if __name__ == "__main__":
    report = (
        ReportBuilder()
        .with_title("Vendas do trimestre")
        .add_section("Resumo executivo")
        .add_section("Produtos mais vendidos")
        .add_chart("Receita por mes")
        .with_footer("Gerado automaticamente")
        .build()
    )

    report.render()
