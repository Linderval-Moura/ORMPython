import os
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey, Table, CheckConstraint
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import date

# Configuração de Conexão
DATABASE_URL = "postgresql://admin:admin123@localhost:5433/orm_python_db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ==========================================
# MAPEAMENTO ORM (Tabelas e Relacionamentos)

# Tabela Associativa (N:N) - Autoria
autoria_table = Table(
    'autoria',
    Base.metadata,
    Column('id_publicacao', Integer, ForeignKey('publicacao.id_publicacao', ondelete='CASCADE'), primary_key=True),
    Column('id_autor', Integer, ForeignKey('autor.id_autor', ondelete='RESTRICT'), primary_key=True)
)

class Usuario(Base):
    __tablename__ = 'usuario'
    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    data_cadastro = Column(Date, default=date.today)
    
    # Relacionamento 1:N
    publicacoes = relationship("Publicacao", back_populates="dono", cascade="all, delete-orphan")

class Genero(Base):
    __tablename__ = 'genero'
    id_genero = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(50), nullable=False, unique=True)
    
    publicacoes = relationship("Publicacao", back_populates="genero")

class Autor(Base):
    __tablename__ = 'autor'
    id_autor = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False, unique=True)
    
    # Relacionamento N:N
    obras = relationship("Publicacao", secondary=autoria_table, back_populates="autores")

class Publicacao(Base):
    __tablename__ = 'publicacao'
    id_publicacao = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(200), nullable=False)
    ano_publicacao = Column(Integer, nullable=False)
    tipo = Column(String(10), nullable=False)
    num_paginas = Column(Integer, nullable=False)
    status = Column(String(15), nullable=False)
    nota = Column(Integer, nullable=True)
    data_inclusao = Column(Date, default=date.today)
    data_inicio_leitura = Column(Date, nullable=True)
    data_fim_leitura = Column(Date, nullable=True)
    
    id_genero = Column(Integer, ForeignKey('genero.id_genero', ondelete='RESTRICT'), nullable=False)
    id_usuario = Column(Integer, ForeignKey('usuario.id_usuario', ondelete='CASCADE'), nullable=False)

    __table_args__ = (
        CheckConstraint('ano_publicacao >= 1500', name='ck_ano_publicacao'),
        CheckConstraint('num_paginas > 0', name='ck_num_paginas'),
        CheckConstraint('nota >= 0 AND nota <= 10', name='ck_nota_valida'),
        CheckConstraint("status IN ('NAO_LIDO', 'LENDO', 'LIDO')", name='ck_status_valido'),
    )

    # Relacionamentos
    dono = relationship("Usuario", back_populates="publicacoes")
    genero = relationship("Genero", back_populates="publicacoes")
    autores = relationship("Autor", secondary=autoria_table, back_populates="obras")
    anotacoes = relationship("Anotacao", back_populates="publicacao", cascade="all, delete-orphan")

class Anotacao(Base):
    __tablename__ = 'anotacao'
    id_anotacao = Column(Integer, primary_key=True, autoincrement=True)
    texto = Column(String, nullable=False)
    trecho_referencia = Column(String, nullable=True)
    data_anotacao = Column(Date, default=date.today)
    
    id_publicacao = Column(Integer, ForeignKey('publicacao.id_publicacao', ondelete='CASCADE'), nullable=False)
    publicacao = relationship("Publicacao", back_populates="anotacoes")