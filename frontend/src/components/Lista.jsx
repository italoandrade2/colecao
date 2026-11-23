function Lista({ series, busca, setBusca }) {
    return (
        <section>
            <h2>Séries cadastradas</h2>

            <input
            placeholder='Buscar por título'
            value={busca}
            onChange={(e) => setBusca(e.target.value)}
            />

            {series.length === 0 ? (
                <p>Nenhum item encontrado</p>
            ) : (
                <ul>
                    {series.map((serie) => (
                    <li key={serie.id}>
                        {serie.titulo} · {serie.plataforma} · {serie.ano} · nota {serie.avaliacao}
                    </li>
                    ))}
                </ul>
            )}
        </section>
    );
}

export default Lista;
