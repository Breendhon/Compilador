import graphviz
from antlr4 import *
from gramaticaParser import gramaticaParser
from gramaticaListener import gramaticaListener

class TreeToGraphvizListener(gramaticaListener):
    """
    Listener que constrói um gráfico Graphviz
    a partir de uma Árvore de Análise (Parse Tree) do ANTLR.
    """
    def __init__(self, rule_names):
        self.rule_names = rule_names
        self.graph = graphviz.Digraph(format='pdf', 
                                      graph_attr={'label': 'Árvore Sintática (Parse Tree)',
                                                  'labelloc': 't',
                                                  'fontsize': '20'})
        self.graph.attr('node', shape='box', style='rounded', 
                          fontname='Arial', fontsize='12')
        self.graph.attr('edge', fontname='Arial', fontsize='10')
        self.node_id = 0
        self.stack = [] # Pilha para rastrear os nós pais

    def _get_node_name(self, ctx):
        """ Pega o nome da regra (ex: 'statement', 'expression') """
        if isinstance(ctx, TerminalNode):
            return "TOKEN"
        return self.rule_names[ctx.getRuleIndex()]

    def enterEveryRule(self, ctx):
        """ Chamado ao entrar em qualquer regra (nó não-terminal) """
        # Cria um ID único para este nó
        current_node_id = str(self.node_id)
        self.node_id += 1
        
        # Pega o nome da regra (ex: 'program', 'statement')
        label = self._get_node_name(ctx)

        # Adiciona o nó ao gráfico
        self.graph.node(current_node_id, label=label)

        # Se houver um pai na pilha, desenha uma aresta
        if self.stack:
            parent_id = self.stack[-1]
            self.graph.edge(parent_id, current_node_id)

        # Empilha este nó para que seus filhos possam se conectar a ele
        self.stack.append(current_node_id)

    def exitEveryRule(self, ctx):
        """ Chamado ao sair de qualquer regra """
        # Remove o nó da pilha
        if self.stack:
            self.stack.pop()

    def visitTerminal(self, node: TerminalNode):
        """ Chamado ao visitar um nó terminal (token) """
        # Cria um ID único
        current_node_id = str(self.node_id)
        self.node_id += 1

        # O label é o próprio texto do token (ex: 'var', 'x', '10')
        label = f'"{node.getText()}"'

        # Adiciona o nó (com uma forma diferente para tokens)
        self.graph.node(current_node_id, label=label, 
                          shape='ellipse', style='filled', fillcolor='lightblue')

        # Conecta ao pai
        if self.stack:
            parent_id = self.stack[-1]
            self.graph.edge(parent_id, current_node_id)

    def render(self, filename="arvore_sintatica.dot", view=True):
        """ Salva e (opcionalmente) abre o gráfico """
        try:
            self.graph.render(filename, view=view, cleanup=True)
            print(f"Visualização da árvore salva como '{filename}.pdf' e aberta.")
        except Exception as e:
            print(f"Erro ao renderizar o gráfico Graphviz: {e}")
            print("Verifique se o Graphviz (comando 'dot') está instalado e no PATH do sistema.")