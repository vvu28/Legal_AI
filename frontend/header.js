function Header({ showTextarea }) {
    const [showPopup, setShowPopup] = React.useState(false);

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
                    />
                )}
                <div id="left-buttons">
                    <button
                        className="header-button"
                        id = "info-button"
                        onClick={() => setShowPopup(true)}
                    >
                        <svg
                            xmlns="http://www.w3.org/2000/svg"
                            width="24"
                            height="24"
                            viewBox="0 0 24 24"
                            fill="#D48F31"
                            stroke="currentColor"
                            strokeWidth="2"
                            strokeLinecap="round"
                            strokeLinejoin="round"
                            className="lucide lucide-circle-question-mark"
                        >
                            <circle cx="12" cy="12" r="10" />
                            <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3" />
                            <path d="M12 17h.01" />
                        </svg>
                    </button>

                    <button className="header-button" id = "filter-button">
                        <svg
                            xmlns="http://www.w3.org/2000/svg"
                            width="24"
                            height="24"
                            viewBox="0 0 24 24"
                            fill="#D48F31"
                            stroke="currentColor"
                            strokeWidth="2"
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
                    <h2>About Curia</h2>
                    <p>
                        Curia is a legal research tool that allows users to search for case law and legal documents. 
                        Simply type in your query and press Enter to discover relevant cases.
                    </p>
                    <p>
                        Use the filter button to refine your search results based on various criteria.
                    </p>

                    <button onClick={() => setShowPopup(false)}>
                        Close
                    </button>
                </div>
                </>
            )}
        </>
    );
}