from database import SessionLocal, Base, engine
from database import Usuario, Genero, Autor, Publicacao, Anotacao
from sqlalchemy import desc, func

# Cria as tabelas se não existirem, caso contrário apenas mapeia
Base.metadata.create_all(bind=engine)

def executar_crud_e_consultas():
    session = SessionLocal()

    print("\n--- INICIANDO OPERAÇÕES ORM ---\n")

    # ==========================================
    # PARTE 3: OPERAÇÕES CRUD

    # CREATE (Inserção de 3 registros em Publicacao, com dependências)
    print("-> 1. CREATE: Inserindo dados...")
    novo_user = Usuario(nome="João Silva ORM", email="joao.orm@email.com")
    novo_genero = Genero(descricao="Suspense ORM")
    novo_autor = Autor(nome="Stephen King ORM")
    
    session.add_all([novo_user, novo_genero, novo_autor])
    session.flush() # Para obter os IDs gerados

    pub1 = Publicacao(titulo="O Iluminado", ano_publicacao=1977, tipo="LIVRO", num_paginas=448, status="NAO_LIDO", id_genero=novo_genero.id_genero, id_usuario=novo_user.id_usuario)
    pub2 = Publicacao(titulo="It: A Coisa", ano_publicacao=1986, tipo="LIVRO", num_paginas=1104, status="LIDO", nota=9, id_genero=novo_genero.id_genero, id_usuario=novo_user.id_usuario)
    pub3 = Publicacao(titulo="Misery", ano_publicacao=1987, tipo="LIVRO", num_paginas=320, status="LENDO", id_genero=novo_genero.id_genero, id_usuario=novo_user.id_usuario)
    
    pub1.autores.append(novo_autor)
    pub2.autores.append(novo_autor)
    
    session.add_all([pub1, pub2, pub3])
    session.commit()
    print("   [OK] 3 Publicações criadas com sucesso!")

    # READ (Listagem com ordenação)
    print("\n-> 2. READ: Listando publicações ordenadas por título...")
    livros = session.query(Publicacao).order_by(Publicacao.titulo).all()
    for livro in livros:
        print(f"   - {livro.titulo} (Status: {livro.status})")

    # UPDATE (Atualizando 1 registro)
    print("\n-> 3. UPDATE: Alterando status de 'O Iluminado' para LENDO...")
    livro_update = session.query(Publicacao).filter(Publicacao.titulo == "O Iluminado").first()
    if livro_update:
        livro_update.status = "LENDO"
        session.commit()
        print(f"   [OK] Novo status: {livro_update.status}")

    # DELETE (Removendo 1 registro)
    print("\n-> 4. DELETE: Removendo 'Misery'...")
    livro_delete = session.query(Publicacao).filter(Publicacao.titulo == "Misery").first()
    if livro_delete:
        session.delete(livro_delete)
        session.commit()
        print("   [OK] Livro deletado com sucesso!")


    # ==========================================
    # PARTE 4: CONSULTAS COM RELACIONAMENTO
    print("\n--- EXECUTANDO CONSULTAS AVANÇADAS ---\n")

    # Consulta (Relacionamento): Listar Entidade A com dados de B (Publicações e seus Autores)
    print("-> Consulta 1: Publicações e seus Autores (JOIN Implícito do ORM)")
    pubs_com_autores = session.query(Publicacao).join(Publicacao.autores).filter(Autor.nome == "Stephen King ORM").all()
    for pub in pubs_com_autores:
        autores_nomes = [a.nome for a in pub.autores]
        print(f"   Livro: {pub.titulo} | Autor(es): {', '.join(autores_nomes)}")

    # Consulta (Relacionamento/Agregação): Contagem de publicações por usuário
    print("\n-> Consulta 2: Quantidade de livros cadastrados por Usuário (Agregação + JOIN)")
    contagem = session.query(Usuario.nome, func.count(Publicacao.id_publicacao).label('total')).outerjoin(Usuario.publicacoes).group_by(Usuario.id_usuario).all()
    for nome, total in contagem:
        print(f"   Usuário: {nome} | Total de Livros: {total}")

    # Consulta (Filtro + Ordenação): Top Livros lidos ordenados pela melhor nota
    print("\n-> Consulta 3: Top Livros Lidos, ordenados por nota (Filtro + DESC)")
    top_livros = session.query(Publicacao).filter(Publicacao.status == "LIDO", Publicacao.nota != None).order_by(desc(Publicacao.nota)).limit(10).all()
    for top in top_livros:
        print(f"   Nota: {top.nota} | Título: {top.titulo}")

    session.close()

if __name__ == "__main__":
    executar_crud_e_consultas()