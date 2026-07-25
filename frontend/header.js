function Header({ showTextarea, showFilter, setShowFilter }) {
    const [showPopup, setShowPopup] = React.useState(false);

    // listen for the Escape key to close the info popup
    React.useEffect(() => {
        const handleKeyDown = (event) => {
            if (event.key === "Escape") {
                setShowPopup(false);
            }
        };
        if (showPopup) { window.addEventListener("keydown", handleKeyDown); }
        // clean up the listener when popup closes or component unmounts
        return () => {
            window.removeEventListener("keydown", handleKeyDown);
        };
    }, [showPopup]); // rerun effect when showPopup state changes

    return (
        <>
            <header className="header">
                {showTextarea && (
                    <textarea 
                        placeholder="discover a case"
                        className="inbox"
                        id="header-textarea"
                        rows="1"
                        onInput={(e) => {
                            e.target.style.height = "auto";
                            e.target.style.height = `${e.target.scrollHeight}px`;
                        }}
                        onKeyDown={(event) => {
                            if (event.key === "Enter" && !event.shiftKey) {
                                event.preventDefault();
                                window.location.href = `results.html?query=${encodeURIComponent(event.target.value)}`;
                            }
                        }}
                    />
                )}
                <div id="left-buttons">
                    <button
                        className={`header-button ${showPopup ? "active" : ""}`}
                        id = "info-button"
                        onClick={() => setShowPopup(true)}
                    >
                        <svg
                            xmlns="http://www.w3.org/2000/svg"
                            width="24"
                            height="24"
                            viewBox="0 0 24 24"
                            fill="${showPopup ? '#999' : '#D48F31'}"
                            stroke="currentColor"
                            strokeWidth="1.7"
                            strokeLinecap="round"
                            strokeLinejoin="round"
                            className="lucide lucide-circle-question-mark"
                        >
                            <circle cx="12" cy="12" r="10" />
                            <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3" />
                            <path d="M12 17h.01" />
                        </svg>
                    </button>

                    <button
                        className={`header-button ${showFilter ? "active" : ""}`}
                        id="filter-button"
                        onClick={() => { setShowFilter(!showFilter) }}
                    >
                        <svg
                            xmlns="http://www.w3.org/2000/svg"
                            width="24"
                            height="24"
                            viewBox="0 0 24 24"
                            fill="#D48F31"
                            stroke="currentColor"
                            strokeWidth="1.7"
                            strokeLinecap="round"
                            strokeLinejoin="round"
                            className="lucide lucide-sliders-horizontal"
                        >
                            <path d="M10 5H3" />
                            <path d="M12 19H3" />
                            <path d="M14 3v4" />
                            <path d="M16 17v4" />
                            <path d="M21 12h-9" />
                            <path d="M21 19h-5" />
                            <path d="M21 5h-7" />
                            <path d="M8 10v4" />
                            <path d="M8 12H3" />
                        </svg>
                    </button>
                </div>
            </header>

            {showPopup && (
                <>
                <div
                    className="overlay"
                    onClick={() => setShowPopup(false)}
                />
                <div className="info-popup">
                <div className="info-popup-header"> 
                    <div className="info-popup-title">
                        <h2>About Curia</h2>
                    </div>
                    <button className="info-close-button" onClick={() => setShowPopup(false)}>
                        X
                    </button>
                </div>
                    <div className = "info-popup-text">
                        <p>
                            Curia is a legal research tool that helps you discover cases like an llm.
                            <br></br><br></br> Unlike an llm, Curia 
                            <span className="underline"> does not hallucinate.</span>
                            <br></br><br></br> Use regular language to find real cases relevant to your query.
                        </p>
                        <p> 
                            Refine your search results with the filter button.
                        </p>
                    </div>
                </div>
                </>
            )}
        </>
    );
}
