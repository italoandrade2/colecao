function Formulario({
    titulo,
    setTitulo,
    plataforma,
    setPlataforma,
    ano,
    setAno,
    avaliacao,
    setAvaliacao,
    cadastrar,
    erro
}) {

    return (
        <section>
            <h2>Cadastro de séries</h2>

            <form onSubmit={cadastrar}>
                <input
                placeholder='Título'
                value={titulo}
                onChange={(e) => setTitulo(e.target.value)}
                required
                />
                <input
                placeholder='Plataforma'
                value={plataforma}
                onChange={(e) => setPlataforma(e.target.value)}
                required
                />
                <input
                placeholder='Ano'
                type='number'
                step='1'
                value={ano}
                onChange={(e) => setAno(e.target.value)}
                required
                />
                <input
                placeholder='Avaliação'
                type='number'
                step='0.1'
                value={avaliacao}
                onChange={(e) => setAvaliacao(e.target.value)}
                required
                />
                <button type='submit'>Cadastrar</button>
            </form>

            {erro && <p style={{ color: 'red' }}>{erro}</p>}
        </section>
    );
}

export default Formulario;
