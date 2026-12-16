from flask import Blueprint, render_template, request, redirect, url_for, session
import pyodbc
from config import get_db_connection


def meus_pedidos_registrar(app):


    #Rota para ver pedidos.
    @app.route('/meus_pedidos')
    def meus_pedidos():
    
        if 'usuario_id' not in session:
    
            return redirect(url_for('usuarios'))
    
        usuario_id = session['usuario_id']
    
        conn = get_db_connection()
        cursor = conn.cursor()
    
        cursor.execute(""" SELECT
                        Id, DataPedido, ValorTotal, Status
                        FROM Pedidos
                        WHERE UsuarioId = ?
                        ORDER BY DataPedido DESC""", (usuario_id,))
    
        pedidos = cursor.fetchall()
    
        conn.close()
    
        return render_template("pedidos/meus_pedidos.html", pedidos=pedidos)


    @app.route('/pedido/<int:pedido_id>')
    def detalhes_pedido(pedido_id):

        if 'usuario_id' not in session:
            return redirect(url_for('usuarios'))

        usuario_id = session['usuario_id']

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT
        
            P.Nome,
            P.Imagem,
            IP.Quantidade,
            IP.PrecoUnitario,

            (IP.Quantidade * IP.PrecoUnitario) AS Subtotal

        FROM ItensPedidos IP

        INNER JOIN Produtos P

        ON IP.ProdutoId = P.Id

        WHERE IP.PedidoId = ?
    """, (pedido_id,))

        itens = cursor.fetchall()

        # Verifica se o pedido pertence ao usuário
        cursor.execute(""" SELECT Status
                            FROM Pedidos
                            WHERE Id = ? AND UsuarioId = ?
                            """, (pedido_id, usuario_id))

        pedido = cursor.fetchone()

        if pedido is None:
            conn.close()
            return redirect(url_for('meus_pedidos'))
        
        conn.close()

        return render_template("pedidos/detalhes_pedidos.html", itens=itens, pedido_id=pedido_id, status_pedido=pedido.Status)



    #Rota para cancelar pedido.
    @app.route('/cancelar_pedido/<int:pedido_id>', methods=['POST'])
    def cancelar_pedido(pedido_id):

        if 'usuario_id' not in session:
            return redirect(url_for('usuarios'))

        conn = get_db_connection()
        cursor = conn.cursor()

        try:
            # 1. Inicia uma transação
            cursor.execute(""" SELECT Status
                               FROM Pedidos WITH (UPDLOCK, ROWLOCK)
                               WHERE Id = ? AND UsuarioId = ?""",
                                 (pedido_id, session['usuario_id']))

      
            pedido = cursor.fetchone()

            if pedido is None:

                conn.rollback()

                return redirect(url_for('meus_pedidos'))


        # Verifica se o status permite cancelamento
            if pedido[0] not in ['Pendente', 'Preparando pedido']:

                conn.rollback()

                return redirect(url_for('meus_pedidos'))


        # 3. Busca os produtos e suas quantidades no pedido
            cursor.execute(""" SELECT ProdutoId, Quantidade
                           FROM ItensPedidos
                           WHERE PedidoId = ?""", (pedido_id,))

            itens = cursor.fetchall()

        # 4. Devolve os produtos ao estoque

            for item in itens:

                cursor.execute(""" UPDATE Produtos
                                    SET Estoque = Estoque + ?
                                    WHERE Id = ?""",
                                    (item.Quantidade, item.ProdutoId))


        # 5. Atualiza o status do pedido para "Cancelado"

            cursor.execute(""" UPDATE Pedidos
                                    SET Status = 'Cancelado'
                                    WHERE Id = ?""", (pedido_id,))

            conn.commit()

        except Exception as erro:
            conn.rollback()
            print(f"Erro ao cancelar pedido: {erro}")

        finally:
            conn.close()

        return redirect(url_for('meus_pedidos'))
        

    


   


    
            
    
                
    
        






    