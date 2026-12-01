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

        conn.close()

        return render_template("pedidos/detalhes_pedidos.html", itens=itens, pedido_id=pedido_id)


   


    
            
    
                
    
        






    