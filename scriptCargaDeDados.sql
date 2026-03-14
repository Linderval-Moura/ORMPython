-- =============================================================
-- PROJETO FINAL - BIBLIOTECA PESSOAL DIGITAL
-- TEMA: Biclioteca Pessoal Digital
-- Aluno: Linderval Moura Matias
-- =============================================================

-- 1. DDL: LIMPEZA E CRIAÇÃO DAS TABELAS

DROP TABLE IF EXISTS ANOTACAO CASCADE;
DROP TABLE IF EXISTS AUTORIA CASCADE;
DROP TABLE IF EXISTS PUBLICACAO CASCADE;
DROP TABLE IF EXISTS AUTOR CASCADE;
DROP TABLE IF EXISTS GENERO CASCADE;
DROP TABLE IF EXISTS USUARIO CASCADE;

-- Banco de Dados
-- CREATE DATABASE orm_python_db;

-- 1. Tabela USUARIO
CREATE TABLE USUARIO (
    id_usuario SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    data_cadastro DATE DEFAULT CURRENT_DATE
);

-- 2. Tabela GENERO
CREATE TABLE GENERO (
    id_genero SERIAL PRIMARY KEY,
    descricao VARCHAR(50) NOT NULL UNIQUE
);

-- 3. Tabela AUTOR
CREATE TABLE AUTOR (
    id_autor SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE
);

-- 4. Tabela PUBLICACAO
CREATE TABLE PUBLICACAO (
    id_publicacao SERIAL PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    ano_publicacao INTEGER NOT NULL CHECK (ano_publicacao >= 1500),
    tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('LIVRO', 'REVISTA')),
    num_paginas INTEGER NOT NULL CHECK (num_paginas > 0),
    status VARCHAR(15) NOT NULL CHECK (status IN ('NAO_LIDO', 'LENDO', 'LIDO')),
    nota INTEGER CHECK (nota BETWEEN 0 AND 10), 
    data_inclusao DATE DEFAULT CURRENT_DATE,
    data_inicio_leitura DATE,
    data_fim_leitura DATE,
    
    id_genero INTEGER NOT NULL,
    id_usuario INTEGER NOT NULL,
    
    CONSTRAINT fk_publicacao_genero FOREIGN KEY (id_genero) 
        REFERENCES GENERO (id_genero) 
        ON DELETE RESTRICT,
        
    CONSTRAINT fk_publicacao_usuario FOREIGN KEY (id_usuario) 
        REFERENCES USUARIO (id_usuario) 
        ON DELETE CASCADE
);

-- 5. Tabela Associativa AUTORIA
CREATE TABLE AUTORIA (
    id_publicacao INTEGER NOT NULL,
    id_autor INTEGER NOT NULL,
    
    PRIMARY KEY (id_publicacao, id_autor),
    
    CONSTRAINT fk_autoria_publicacao FOREIGN KEY (id_publicacao) 
        REFERENCES PUBLICACAO (id_publicacao) 
        ON DELETE CASCADE,
        
    CONSTRAINT fk_autoria_autor FOREIGN KEY (id_autor) 
        REFERENCES AUTOR (id_autor) 
        ON DELETE RESTRICT
);

-- 6. Tabela ANOTACAO
CREATE TABLE ANOTACAO (
    id_anotacao SERIAL PRIMARY KEY,
    texto TEXT NOT NULL,
    trecho_referencia TEXT,
    data_anotacao DATE DEFAULT CURRENT_DATE,
    id_publicacao INTEGER NOT NULL,
    
    CONSTRAINT fk_anotacao_publicacao FOREIGN KEY (id_publicacao) 
        REFERENCES PUBLICACAO (id_publicacao) 
        ON DELETE CASCADE
);


-- =============================================================
-- 2. DML: CARGA DE DADOS DE TESTE (INSERTs)
-- =============================================================

-- Inserindo Usuários  
INSERT INTO USUARIO (nome, email) VALUES 
('Matias Souza', 'matias@email.com'),
('Ana Clara', 'ana@email.com'),
('Carlos Lima', 'carlos@email.com');

-- Inserindo Gêneros
INSERT INTO GENERO (descricao) VALUES 
('Ficção Científica'),
('Tecnologia'),
('Fantasia'),
('Biografia');

-- Inserindo Autores
INSERT INTO AUTOR (nome) VALUES 
('Isaac Asimov'),
('Robert C. Martin'),
('J.K. Rowling'),
('Walter Isaacson');

-- Inserindo Publicações 
INSERT INTO PUBLICACAO (titulo, ano_publicacao, tipo, num_paginas, status, nota, data_inicio_leitura, data_fim_leitura, id_genero, id_usuario) 
VALUES ('Fundação', 1951, 'LIVRO', 250, 'LIDO', 10, '2023-01-10', '2023-02-01', 1, 1);

INSERT INTO PUBLICACAO (titulo, ano_publicacao, tipo, num_paginas, status, nota, data_inicio_leitura, id_genero, id_usuario) 
VALUES ('Clean Code', 2008, 'LIVRO', 464, 'LENDO', NULL, '2023-10-05', 2, 1);

INSERT INTO PUBLICACAO (titulo, ano_publicacao, tipo, num_paginas, status, nota, id_genero, id_usuario) 
VALUES ('Harry Potter e a Pedra Filosofal', 1997, 'LIVRO', 223, 'NAO_LIDO', NULL, 3, 2);

INSERT INTO PUBLICACAO (titulo, ano_publicacao, tipo, num_paginas, status, nota, data_inicio_leitura, data_fim_leitura, id_genero, id_usuario) 
VALUES ('Wired Magazine - AI Issue', 2023, 'REVISTA', 80, 'LIDO', 8, '2023-09-01', '2023-09-03', 2, 3);

INSERT INTO PUBLICACAO (titulo, ano_publicacao, tipo, num_paginas, status, nota, data_inicio_leitura, data_fim_leitura, id_genero, id_usuario) 
VALUES ('Steve Jobs', 2011, 'LIVRO', 656, 'LIDO', 9, '2022-05-15', '2022-06-20', 4, 1);
 
-- Inserindo Vínculos de Autoria
INSERT INTO AUTORIA (id_publicacao, id_autor) VALUES (1, 1);
INSERT INTO AUTORIA (id_publicacao, id_autor) VALUES (2, 2);
INSERT INTO AUTORIA (id_publicacao, id_autor) VALUES (3, 3);
INSERT INTO AUTORIA (id_publicacao, id_autor) VALUES (4, 2);
INSERT INTO AUTORIA (id_publicacao, id_autor) VALUES (5, 4);

-- Inserindo Anotações
INSERT INTO ANOTACAO (texto, trecho_referencia, id_publicacao) 
VALUES ('Conceito de nomes significativos é essencial.', 'Nomes de variáveis devem revelar intenção.', 2);

INSERT INTO ANOTACAO (texto, trecho_referencia, id_publicacao) 
VALUES ('A parte sobre o campo de distorção da realidade é fascinante.', NULL, 5);

INSERT INTO ANOTACAO (texto, trecho_referencia, id_publicacao) 
VALUES ('A psico-história prevê o futuro das massas, não de indivíduos.', 'Harry Seldon prevê a queda do império.', 1);