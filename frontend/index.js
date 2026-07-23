function enterQuery(query) {
    //switch to the query results page with the query as a parameter
    window.location.href = `results.html?query=${encodeURIComponent(query)}`;
}

function App() {
    return (
        <>
            <Header />
            <main>
                <h1 className="title">curia</h1>

                <textarea
                    className="inbox"
                    placeholder="discover a case"
                    rows="2"
                    onInput={(e) => {
                        e.target.style.height = "auto";
                        e.target.style.height = `${e.target.scrollHeight}px`;
                    }}
                    onKeyDown={(event) => {
                        if (event.key === "Enter" && !event.shiftKey) {
                            event.preventDefault();
                            enterQuery(event.target.value);
                        }
                    }}
                />
            </main>
        </>
    );
}

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(<App />);