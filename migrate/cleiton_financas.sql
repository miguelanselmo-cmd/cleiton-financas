CREATE DATABASE if NOT exists db_cleiton_financas;
USE db_cleiton_financas;

CREATE TABLE if NOT exists tb_alunos (
 cpf VARCHAR(11) PRIMARY KEY,
 nome_aluno VARCHAR(100) NOT NULL
);




CREATE TABLE if NOT exists tb_bonus (
 categoria VARCHAR(10) PRIMARY KEY ,
 valor DECIMAL(3,2) NOT NULL,
 descricao VARCHAR(10) NOT NULL
);


CREATE TABLE if NOT exists tb_professores (
 id_professor INT PRIMARY KEY AUTO_INCREMENT,
 nome_professor VARCHAR(10) NOT NULL,
 categoria VARCHAR(10) NOT NULL,
 FOREIGN KEY (categoria) REFERENCES tb_bonus (categoria)
);


CREATE TABLE if NOT exists tb_enderecos (
 cod_endereco INT PRIMARY KEY AUTO_INCREMENT,
 rua VARCHAR(100) NOT NULL,
 numero VARCHAR(10) NOT NULL,
 bairro VARCHAR(100) NOT NULL,
 cidade VARCHAR(100) NOT NULL,
 estado VARCHAR(2) NOT NULL,
 cpf VARCHAR(11) NOT NULL
);



CREATE TABLE if NOT exists tb_telefones (
 numero VARCHAR(15) PRIMARY KEY,
 tipo VARCHAR(50) NOT NULL,
 cpf VARCHAR(11) NOT NULL,
 FOREIGN KEY (cpf) REFERENCES tb_alunos (cpf)
);




CREATE TABLE if NOT exists tb_cursos (
 id_curso INT PRIMARY KEY,
 titulo VARCHAR(10) NOT NULL,
 id_professor INT NOT NULL,
 FOREIGN KEY (id_professor) REFERENCES tb_professores (id_professor)
);




CREATE TABLE if NOT exists tb_matriculas (
 id_matricula INT PRIMARY KEY,
 data_matricula DATE NOT NULL,
 preco DECIMAL(7,2) NOT NULL,
 cpf VARCHAR(11) NOT NULL,
 id_curso INT NOT NULL,
 FOREIGN KEY (id_curso) REFERENCES tb_cursos (id_curso),
 FOREIGN KEY (cpf) REFERENCES tb_alunos (cpf)
);