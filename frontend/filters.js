function StateSelector() {
    const [search, setSearch] = React.useState("");
    const [selectedStates, setSelectedStates] = React.useState([]);

    const states = [
        "Alabama","Alaska","Arizona","Arkansas","California","Colorado",
        "Connecticut","Delaware","Florida","Georgia","Hawaii","Idaho",
        "Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana",
        "Maine","Maryland","Massachusetts","Michigan","Minnesota",
        "Mississippi","Missouri","Montana","Nebraska","Nevada",
        "New Hampshire","New Jersey","New Mexico","New York",
        "North Carolina","North Dakota","Ohio","Oklahoma","Oregon",
        "Pennsylvania","Rhode Island","South Carolina","South Dakota",
        "Tennessee","Texas","Utah","Vermont","Virginia","Washington",
        "West Virginia","Wisconsin","Wyoming"
    ];

    const filtered = states.filter(state =>
        state.toLowerCase().includes(search.toLowerCase()) &&
        !selectedStates.includes(state)
    );

    function addState(state) {
        setSelectedStates([...selectedStates, state]);
        setSearch("");
    }

    function removeState(state) {
        setSelectedStates(
            selectedStates.filter(s => s !== state)
        );
    }

    return (
        <div className="state-selector">

            <input
                type="text"
                placeholder="Search states..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
            />

            {selectedStates.length > 0 && (
                <div className="chips">
                    {selectedStates.map(state => (
                        <div
                            key={state}
                            className="chip"
                        >
                            {state}

                            <button
                                onClick={() => removeState(state)}
                            >
                                ×
                            </button>
                        </div>
                    ))}
                </div>
            )}

            {search && (
                <div className="dropdown">
                    {filtered.map(state => (
                        <div
                            key={state}
                            className="dropdown-item"
                            onClick={() => addState(state)}
                        >
                            {state}
                        </div>
                    ))}
                </div>
            )}

        </div>
    );
}

function Filters() {
    const [jurisdictions, setJurisdictions] = React.useState([]);
    const [courts, setCourts] = React.useState([]);
    const [dateRange, setDateRange] = React.useState("Any time");

    function toggleItem(value, state, setState) {
        if (state.includes(value)) {
            setState(state.filter(item => item !== value));
        } else {
            setState([...state, value]);
        }
    }

    return (
        <aside className="filter-panel">

            <div className="filter-group" id="filter-title"><h2>Filter by</h2></div>

            {/* ---------------- Jurisdiction ---------------- */}

            <div className="filter-group">
                <span className="underline">Jurisdiction</span>

                <label className="filter-label">
                    <input
                        type="checkbox"
                        checked={jurisdictions.includes("Federal")}
                        onChange={() =>
                            toggleItem(
                                "Federal",
                                jurisdictions,
                                setJurisdictions
                            )
                        }
                    />
                    Federal
                </label>

                <label>
                    <input
                        type="checkbox"
                        checked={jurisdictions.includes("State")}
                        onChange={() =>
                            toggleItem(
                                "State",
                                jurisdictions,
                                setJurisdictions
                            )
                        }
                    />
                    State
                </label>

                {jurisdictions.includes("State") && (
                    <StateSelector />
                )}
            </div>

            {/* ---------------- Court ---------------- */}

            <div className="filter-group">
                <span className="underline">Court</span>

                {["Supreme Court", "Appellate", "Trial"].map(court => (
                    <label
                        key={court}
                        className="filter-label"
                    >
                        <input
                            type="checkbox"
                            checked={courts.includes(court)}
                            onChange={() =>
                                toggleItem(
                                    court,
                                    courts,
                                    setCourts
                                )
                            }
                        />
                        {court}
                    </label>
                ))}
            </div>

            {/* ---------------- Date ---------------- */}

            <div className="filter-group">
                <span className="underline">Date</span>

                {[
                    "Any time",
                    "Last 5 years",
                    "Last 10 years",
                    "Custom"
                ].map(option => (
                    <label
                        key={option}
                        className="filter-label"
                    >
                        <input
                            type="radio"
                            name="date"
                            value={option}
                            checked={dateRange === option}
                            onChange={(e) =>
                                setDateRange(e.target.value)
                            }
                        />
                        {option}
                    </label>
                ))}
            </div>

        </aside>
    );
}