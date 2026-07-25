function App() {
    const [results, setResults] = React.useState([]);
    const [loading, setLoading] = React.useState(true);
    const [showFilter, setShowFilter] = React.useState(false);

    React.useEffect(() => {
        const params = new URLSearchParams(window.location.search);
        const query = params.get("query");

        fetch('http://localhost:5000/api/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query }),
        })
        .then(response => response.json())
        .then(data => {
            setResults(data.results);
            setLoading(false);
        })
        .catch(error => {
            console.error('Error:', error);
            setLoading(false);
        });
    }, []); // empty array = run once, when the component first mounts

    return (
        <>
            <Header 
                showTextarea
                showFilter={showFilter}
                setShowFilter={setShowFilter} 
            />
            <div className="page">
                <main className="content">
                    {loading ? (
                        <p>Loading...</p>
                    ) : (
                        <ul>
                            {results.map((doc, i) => (
                                <li key={i}>{doc.content}</li>
                            ))}
                        </ul>
                    )}
                </main>
                {showFilter && (
                    <Filters />
                )}
            </div>
        </>
    );
}

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(<App />);