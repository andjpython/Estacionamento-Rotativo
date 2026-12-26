-- Executar em uma nova conexão local. Apenas objetos temporários da sessão.
SET NOCOUNT ON;
CREATE TABLE #origem (
    id_externo varchar(12) PRIMARY KEY,
    nome nvarchar(60) NOT NULL,
    cpf_teste char(11) NOT NULL,
    email varchar(100) NULL,
    bloco char(1) NOT NULL,
    apartamento int NOT NULL,
    pcd bit NOT NULL,
    ativo bit NOT NULL
);
-- CPFs deliberadamente inválidos. Usar somente como chaves simuladas.
INSERT #origem VALUES
('T01','Pessoa Teste 01','00000000000','t01@example.invalid','A',101,0,1),
('T02','Pessoa Teste 02','11111111111','t02@example.invalid','A',101,0,1),
('T03','Pessoa Teste 03','22222222222','t03@example.invalid','B',101,1,1),
('T04','Pessoa Teste 04','33333333333','t04@example.invalid','B',102,0,1),
('T05','Pessoa Teste 05','44444444444','t05@example.invalid','B',103,0,0),
('T06','Pessoa Teste 06','55555555555',NULL,'C',201,0,1),
('T07','Pessoa Teste 07','66666666666','t07@example.invalid','C',202,0,1),
('T08','Pessoa Teste 08','66666666666','t08@example.invalid','C',203,0,1),
('T09','Pessoa Teste 09','77777777777','duplo@example.invalid','D',301,0,1),
('T10','Pessoa Teste 10','88888888888','duplo@example.invalid','D',302,0,1);

CREATE TABLE #veiculos (codigo varchar(10) PRIMARY KEY, titular varchar(12), tipo varchar(8));
INSERT #veiculos VALUES ('TESTE01','T01','carro'), ('TESTE02','T01','moto'),
('TESTE03','T02','carro'), ('TESTE04','T03','carro');

-- A simulação aponta divergências para revisão, sem decidir o cadastro oficial.
WITH dados AS (
    SELECT *, COUNT(*) OVER (PARTITION BY cpf_teste) AS ncpf,
              COUNT(*) OVER (PARTITION BY email) AS nemail
    FROM #origem
)
SELECT id_externo, bloco, apartamento, pcd,
    CASE WHEN ativo=0 THEN 'INATIVO'
         WHEN email IS NULL THEN 'SEM_EMAIL'
         WHEN ncpf>1 THEN 'CPF_REPETIDO'
         WHEN nemail>1 THEN 'EMAIL_COMPARTILHADO'
         ELSE 'SEM_PENDENCIA_SIMULADA' END AS resultado,
    (SELECT COUNT(*) FROM #veiculos WHERE titular=d.id_externo) AS veiculos
INTO #resultado FROM dados d;

IF (SELECT COUNT(*) FROM #resultado) <> 10
 OR (SELECT COUNT(*) FROM #resultado WHERE resultado='SEM_PENDENCIA_SIMULADA') <> 4
 OR (SELECT COUNT(*) FROM #resultado WHERE resultado='CPF_REPETIDO') <> 2
 OR (SELECT COUNT(*) FROM #resultado WHERE resultado='EMAIL_COMPARTILHADO') <> 2
 OR NOT EXISTS (SELECT 1 FROM #resultado WHERE id_externo='T05' AND resultado='INATIVO')
 OR NOT EXISTS (SELECT 1 FROM #resultado WHERE id_externo='T06' AND resultado='SEM_EMAIL')
 OR NOT EXISTS (SELECT 1 FROM #resultado WHERE id_externo='T04' AND veiculos=0)
 OR NOT EXISTS (SELECT 1 FROM #resultado WHERE id_externo='T01' AND veiculos=2)
 THROW 51000, 'Falha na conferencia do cadastro ficticio.', 1;
SELECT * FROM #resultado ORDER BY id_externo;
