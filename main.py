# Importa a biblioteca 'sys' para acessar argumentos da linha de comando
import sys

# Importa todos os componentes principais do runtime do ANTLR4
from antlr4 import *

# Importa o Analisador Léxico (Lexer)
from gramaticaLexer import gramaticaLexer

# Importa o Analisador Sintático (Parser)
from gramaticaParser import gramaticaParser

# Importa a sua classe 'InterpretadorVisitor'
from interpretador_visitor import InterpretadorVisitor

# Importa o 'ParseTreeWalker', que é o "caminhante"
# necessário para o padrão Listener (que o visualizador usa)
from antlr4 import ParseTreeWalker 

# Importa o seu novo listener que "traduz" a árvore para Graphviz
from visualizador_arvore import TreeToGraphvizListener


def gerar_arvore(arquivo):
    """
    Função auxiliar que lê o arquivo e gera a Árvore Sintática.
    Retorna (tree, parser) ou (None, None) em caso de erro.
    """
    try:
        # Lê o conteúdo do arquivo
        with open(arquivo, 'r', encoding='utf-8') as f:
            codigo = f.read()
        
        # --- Início do Pipeline do ANTLR ---
        input_stream = InputStream(codigo)
        lexer = gramaticaLexer(input_stream)
        token_stream = CommonTokenStream(lexer)
        parser = gramaticaParser(token_stream)
        
        # Gera a árvore sintática
        tree = parser.program()
        
        # Verifica se houve erros de sintaxe
        if parser.getNumberOfSyntaxErrors() > 0:
            print("Erro de sintaxe encontrado! Não é possível continuar.")
            return None, None
            
        # Retorna a árvore e o parser (precisamos do parser para os nomes das regras)
        return tree, parser
        
    except FileNotFoundError:
        print(f"Erro: Arquivo '{arquivo}' não encontrado!")
        return None, None
    except Exception as e:
        print(f"Erro ao gerar a árvore: {e}")
        return None, None


def executar_interpretador(tree):
    """
    Função auxiliar que executa o interpretador (Visitor) na árvore.
    """
    try:
        print(f"\n=== Iniciando Execução ===\n")
        
        # Cria o interpretador
        interpretador = InterpretadorVisitor()
        
        # Inicia a execução
        interpretador.visit(tree) 
        
        print("\n=== Execução concluída com sucesso! ===")
        
    except Exception as e:
        print(f"Erro durante a execução: {e}")
        import traceback
        traceback.print_exc()

def visualizar_arvore_graphviz(tree, parser):
    """
    Função auxiliar que usa o Listener para gerar o gráfico com Graphviz.
    """
    print("\nGerando visualização da árvore (Graphviz)...")
    
    # 1. Cria o listener 'tradutor'
    #    (passamos 'parser.ruleNames' para ele saber o nome de cada regra)
    listener = TreeToGraphvizListener(parser.ruleNames)
    
    # 2. Cria o 'caminhante' (ParseTreeWalker)
    walker = ParseTreeWalker()
    
    # 3. Inicia a caminhada.
    #    O walker vai "andar" pela árvore ('tree') e chamar os
    #    métodos do 'listener' (ex: enterEveryRule, visitTerminal).
    walker.walk(listener, tree)
    
    # 4. Renderiza e abre o PDF
    #    O 'listener.graph' agora contém o gráfico completo.
    listener.render(filename='arvore_sintatica.dot', view=True)


def main():
    # Verifica os argumentos da linha de comando
    if len(sys.argv) < 2:
        sys.exit(1)
    
    arquivo = sys.argv[1]
    
    # Verifica as flags
    visualizar = '--visualizar' in sys.argv or '-v' in sys.argv
    apenas_arvore = '--apenas-arvore' in sys.argv
    
    # --- FLUXO PRINCIPAL ---
    
    # 1. Sempre gera a árvore primeiro
    print(f"=== Analisando: {arquivo} ===")
    tree, parser = gerar_arvore(arquivo)
    
    # Se a árvore for None, significa que houve um erro (ex: arquivo não encontrado)
    if tree is None:
        sys.exit(1)
        
    # 2. Visualiza se '--visualizar' ou '--apenas-arvore' foi pedido
    if visualizar or apenas_arvore:
        visualizar_arvore_graphviz(tree, parser)
    
    # 3. Executa o interpretador, A MENOS QUE '--apenas-arvore' tenha sido pedido
    if not apenas_arvore:
        executar_interpretador(tree)
    else:
        print("\nOpção '--apenas-arvore' detectada. Execução do interpretador pulada.")


# Ponto de entrada padrão do Python
if __name__ == "__main__":
    main()