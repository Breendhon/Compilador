from gramaticaParser import gramaticaParser
# Importa a classe base 'gramaticaVisitor'
# Este arquivo (gramaticaVisitor.py) deve ser gerado pelo ANTLR
# usando o comando: antlr4 -Dlanguage=Python3 gramatica.g4 -visitor
from gramaticaVisitor import gramaticaVisitor
# Esta classe base já contém a lógica para "andar" na árvore
# (o método 'visit' principal e 'visitChildren')
class InterpretadorVisitor(gramaticaVisitor):
    def __init__(self):
        # É um dicionário que armazena {nome_variavel: {dicionario_propriedades}}
        self.variaveis = {}

    # ========== DECLARAÇÃO DE VARIÁVEIS ==========
    
    # Este é um "statement" (comando), não uma expressão.
    # Sua função é realizar uma AÇÃO (modificar 'self.variaveis'),
    # por isso ele não RETORNA nada.
    def visitVariableDeclaration(self, ctx: gramaticaParser.VariableDeclarationContext):
        nome = ctx.ID().getText() # Pega o nome da variável
        tipo_nome = ctx.type_().getText() # Pega o texto do tipo (ex: "Int")

        valor = None # Valor padrão se não houver inicialização (ex: var x: Int)
        
        # Se a regra 'variableDeclaration' tiver uma 'expression' (ex: ... = 5)
        if ctx.expression():
            # 4. CHAVE DA MUDANÇA:
            # 'self.visit(ctx.expression())' é a chamada mágica.
            # Ele "mergulha" na árvore da expressão, chama os métodos
            # (ex: visitAdditiveExpr, visitIntLiteral) e, no final,
            # RETORNA o valor calculado (ex: 5).
            valor = self.visit(ctx.expression())
        
        # Armazena a nova variável na memória
        self.variaveis[nome] = {
            'tipo': tipo_nome,
            'valor': valor,
            'mutavel': ctx.VAR() is not None # 'mutavel' é True se for 'var'
        }
    
    # ========== ATRIBUIÇÃO ==========
    
    # Outro "statement" que realiza uma ação e não retorna valor.
    def visitAssignment(self, ctx: gramaticaParser.AssignmentContext):
        nome = ctx.ID().getText() # Pega o nome da variável (ex: 'i')
        
        # 5. Mesmo padrão: visita o filho e pega o valor retornado
        # A gramática para 'assignment' tem duas 'expression's
        # (uma para índice de array, 'arr[i]', e outra para o valor, '= 5').
        # 'ctx.expression()' retorna uma LISTA de todas as expressões.
        # A expressão do VALOR é sempre a ÚLTIMA da lista.
        # Por isso, usamos '[-1]' para pegar o valor de '... = 5'.
        valor = self.visit(ctx.expression()[-1])
        
        # Validações
        if nome not in self.variaveis:
            raise Exception(f"Variável '{nome}' não foi declarada")
        if not self.variaveis[nome]['mutavel']:
            raise Exception(f"Não é possível alterar '{nome}' (let)")
        
        # Atualiza o valor na memória
        self.variaveis[nome]['valor'] = valor
    
    # ========== ATRIBUIÇÃO COMPOSTA ==========

    # Outro "statement" (ex: i += 1)
    def visitCompoundAssignment(self, ctx: gramaticaParser.CompoundAssignmentContext):
        nome = ctx.ID().getText() # Pega o 'i'
        # Visita a expressão da direita (o '1') e pega seu valor
        # (Aqui só há uma 'expression', então '[-1]' não é necessário)
        valor_direita = self.visit(ctx.expression())
        
        # Validações
        if nome not in self.variaveis:
            raise Exception(f"Variável '{nome}' não foi declarada")
        if not self.variaveis[nome]['mutavel']:
            raise Exception(f"Não é possível alterar '{nome}' (let)")

        # Pega o valor atual da variável
        valor_esquerda = self.variaveis[nome]['valor']
        
        # Calcula o novo resultado
        if ctx.PLUSEQ():
            resultado = valor_esquerda + valor_direita
        elif ctx.MINUSEQ():
            resultado = valor_esquerda - valor_direita
        elif ctx.MULTEQ():
            resultado = valor_esquerda * valor_direita
        elif ctx.DIVEQ():
            resultado = valor_esquerda // valor_direita
        
        # Atualiza o valor na memória
        self.variaveis[nome]['valor'] = resultado

    # ========== LITERAIS (RETORNAM VALORES) ==========
    
    # 6. Métodos de expressão agora RETORNAM seus valores
    # Estes são os "casos base" da recursão do Visitor.
    # Eles não visitam mais nada; apenas convertem o texto do token
    # em um valor Python e o RETORNAM.
    
    def visitIntLiteral(self, ctx: gramaticaParser.IntLiteralContext):
        # Converte o texto '5' para o inteiro 5 e o retorna
        return int(ctx.INT_LITERAL().getText())
    
    def visitStringLiteral(self, ctx: gramaticaParser.StringLiteralContext):
        # Pega o texto '"ola"' e retorna 'ola' (removendo as aspas)
        return ctx.STRING_LITERAL().getText()[1:-1]
    
    def visitTrueLiteral(self, ctx: gramaticaParser.TrueLiteralContext):
        # Retorna o valor booleano True do Python
        return True
    
    def visitFalseLiteral(self, ctx: gramaticaParser.FalseLiteralContext):
        # Retorna o valor booleano False do Python
        return False
    
    # ========== EXPRESSÕES (RETORNAM VALORES) ==========

    # Chamado quando um ID (nome de variável) é usado numa expressão (ex: y = x + 1)
    def visitIdentifierExpr(self, ctx: gramaticaParser.IdentifierExprContext):
        nome = ctx.ID().getText() # Pega o 'x'
        if nome not in self.variaveis:
            raise Exception(f"Variável '{nome}' não foi declarada")
        # Busca o valor de 'x' na memória e o RETORNA
        return self.variaveis[nome]['valor']

    # Chamado para parênteses (ex: (2 + 3))
    def visitParenExpr(self, ctx: gramaticaParser.ParenExprContext):
        # Apenas "ignora" os parênteses e visita a expressão interna.
        # O valor retornado por 'self.visit(ctx.expression())' (ex: 5)
        # é simplesmente retornado por esta função.
        return self.visit(ctx.expression())

    # Este é o "passo recursivo"
    def visitAdditiveExpr(self, ctx: gramaticaParser.AdditiveExprContext):
        # 7. Mágica do Visitor:
        # 'self.visit(ctx.expression(0))' visita o filho da ESQUERDA.
        # A visita desce na árvore até atingir um literal (ex: 'visitIntLiteral')
        # que retorna um valor (ex: 2).
        esquerda = self.visit(ctx.expression(0)) # Recebe o valor 2
        
        # 'self.visit(ctx.expression(1))' visita o filho da DIREITA.
        direita = self.visit(ctx.expression(1)) # Recebe o valor 3
        
        # Agora que temos os valores 2 e 3, podemos calcular.
        if ctx.ADD():
            resultado = esquerda + direita
        else:  # SUB
            resultado = esquerda - direita
        
        # ...e RETORNAR o resultado (5) para quem o chamou.
        return resultado
    
    # O padrão se repete para todas as outras operações binárias:
    def visitMultiplicativeExpr(self, ctx: gramaticaParser.MultiplicativeExprContext):
        esquerda = self.visit(ctx.expression(0)) # Pega o valor da esquerda
        direita = self.visit(ctx.expression(1)) # Pega o valor da direita
        
        # Calcula e retorna
        if ctx.MUL():
            return esquerda * direita
        elif ctx.DIV():
            return esquerda // direita # Divisão inteira
        else:  # MOD
            return esquerda % direita
    
    def visitRelationalExpr(self, ctx: gramaticaParser.RelationalExprContext):
        esquerda = self.visit(ctx.expression(0))
        direita = self.visit(ctx.expression(1))
        
        # Compara os valores e RETORNA o booleano (True/False)
        if ctx.GT(): return esquerda > direita
        if ctx.LT(): return esquerda < direita
        if ctx.GTE(): return esquerda >= direita
        if ctx.LTE(): return esquerda <= direita
    
    def visitEqualityExpr(self, ctx: gramaticaParser.EqualityExprContext):
        esquerda = self.visit(ctx.expression(0))
        direita = self.visit(ctx.expression(1))
        
        if ctx.EQ():
            return esquerda == direita
        else:  # NEQ
            return esquerda != direita

    # Implementa "curto-circuito" (para '&&')
    def visitLogicalAndExpr(self, ctx: gramaticaParser.LogicalAndExprContext):
        # 1. Visita e obtém o valor da esquerda
        esquerda = self.visit(ctx.expression(0))
        # 2. Se a esquerda for 'False', não precisa visitar a direita
        if not esquerda:
            return False # Já retorna False
        # 3. Se for 'True', o resultado da expressão é o valor da direita
        return self.visit(ctx.expression(1))
    
    # Implementa "curto-circuito" (para '||')
    def visitLogicalOrExpr(self, ctx: gramaticaParser.LogicalOrExprContext):
        # 1. Visita e obtém o valor da esquerda
        esquerda = self.visit(ctx.expression(0))
        # 2. Se a esquerda for 'True', não precisa visitar a direita
        if esquerda:
            return True # Já retorna True
        # 3. Se for 'False', o resultado da expressão é o valor da direita
        return self.visit(ctx.expression(1))

    # Operador unário (ex: !true ou -5)
    def visitUnaryExpr(self, ctx: gramaticaParser.UnaryExprContext):
        # Visita o único filho (ex: 'true' ou '5')
        valor = self.visit(ctx.expression())
        
        # Aplica a operação e retorna
        if ctx.NOT():
            return not valor
        if ctx.SUB(): # Usando SUB (como na gramática) para negativo
            return -valor
        return valor

    # ========== RANGE (RETORNA VALOR) ==========
    
    def visitClosedRangeExpr(self, ctx: gramaticaParser.ClosedRangeExprContext):
        inicio = self.visit(ctx.expression(0)) # Pega o valor de início (ex: 1)
        fim = self.visit(ctx.expression(1)) # Pega o valor de fim (ex: 5)
        # Cria e RETORNA a lista de Python [1, 2, 3, 4, 5]
        return list(range(inicio, fim + 1))
    
    # ========== ENTRADA (RETORNA VALOR) ==========

    # Chamado para readInt()
    def visitReadIntExpr(self, ctx: gramaticaParser.ReadIntExprContext):
        try:
            # Pausa o programa, espera o usuário digitar
            # Converte a entrada para int e a RETORNA
            return int(input()) 
        except ValueError:
            raise Exception("Entrada inválida, esperado um Int")

    # Chamado para readString()
    def visitReadStringExpr(self, ctx: gramaticaParser.ReadStringExprContext):
        # Pausa e RETORNA o texto (string) que o usuário digitou
        return input()

    # ========== PRINT (STATEMENT) ==========
    
    # Este é um "statement", não retorna valor.
    def visitPrintStatement(self, ctx: gramaticaParser.PrintStatementContext):
        valores = []
        # Itera por todas as expressões no 'print' (ex: print(a, b, c))
        for expr in ctx.expression():
            # Visita cada expressão (ex: 'a', 'b', 'c')
            # e anexa o valor retornado (o valor de 'a', 'b', 'c')
            # à lista 'valores'.
            valores.append(self.visit(expr))
        
        # O operador '*' (splat) do Python desempacota a lista
        # (ex: [1, 2] vira os argumentos 1, 2 para o print)
        print(*valores)
    
    # ========== IF/ELSE (STATEMENT) ==========
    
    # Este é um "statement" que controla o fluxo, não retorna valor.
    def visitIfStatement(self, ctx: gramaticaParser.IfStatementContext):
        # 1. Visita a condição do 'if' (ex: a == 20)
        if self.visit(ctx.expression(0)):
            # Se for True, visita o primeiro bloco
            self.visit(ctx.block(0)) 
            return  # Para a execução do 'if'
            
        # 2. Itera pelos 'else if's (se houver)
        num_else_ifs = len(ctx.expression()) - 1
        for i in range(num_else_ifs):
            # Visita a condição do 'else if'
            if self.visit(ctx.expression(i + 1)):
                # Se for True, visita o bloco correspondente
                self.visit(ctx.block(i + 1))
                return # Para a execução

        # 3. Se houver um bloco 'else'
        # A lógica é: se o número de blocos for MAIOR que o número de expressões...
        # (ex: 2 blocos (if, else) > 1 expressão (if))
        if len(ctx.block()) > len(ctx.expression()):
            
            # --- CORREÇÃO AQUI ---
            # Pega a lista de blocos com 'ctx.block()'
            # e então pega o último item com '[-1]'
            self.visit(ctx.block()[-1])
            # --- FIM DA CORREÇÃO ---
    
    def visitForStatement(self, ctx: gramaticaParser.ForStatementContext):
        variavel = ctx.ID().getText() # Pega o nome (ex: 'i')
        
        # Visita a expressão do 'in' (ex: 1...5) e pega o valor retornado
        # (que deve ser uma lista, ex: [1, 2, 3, 4, 5])
        iterable = self.visit(ctx.expression())
        
        if not isinstance(iterable, (list, range)):
            raise Exception("Loop 'for' espera um range ou lista")
        
        # Salva o valor antigo da variável (para restaurar depois do loop)
        valor_antigo = self.variaveis.get(variavel, None)
        
        # Inicia um loop 'for' normal do Python
        for valor in iterable:
            # A cada iteração, atualiza a variável do loop na memória
            self.variaveis[variavel] = {
                'tipo': 'Int',
                'valor': valor,
                'mutavel': False # Variável de loop é 'let' (constante)
            }
            # Visita (executa) o bloco de código { ... }
            self.visit(ctx.block())

        # Após o loop terminar, restaura a variável ao seu valor original
        if valor_antigo:
            self.variaveis[variavel] = valor_antigo
        else:
            # Se a variável não existia antes, remove ela da memória
            del self.variaveis[variavel]
            
    # ========== WHILE (STATEMENT) ==========
    
    # O 'while' fica muito mais limpo com o Visitor
    def visitWhileStatement(self, ctx: gramaticaParser.WhileStatementContext):
        # 1. Inicia um loop 'while' do Python.
        # A condição do loop é o *resultado* de visitar a expressão
        # (ex: 'i < 5'). 'self.visit' é chamado a CADA iteração.
        while self.visit(ctx.expression()):
            # 2. Se a condição retornar True, visita (executa) o bloco.
            self.visit(ctx.block())
            # 3. O 'while' do Python automaticamente volta ao passo 1,
            #    re-avaliando a condição (visitando 'ctx.expression()' de novo).