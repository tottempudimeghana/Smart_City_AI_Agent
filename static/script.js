// ---------------- ANALYZE COMPLAINT ---------------- //

async function analyzeComplaint() {


    const citizenName =

        document.getElementById(
            "citizen_name"
        ).value;


    const complaint =

        document.getElementById(
            "complaint"
        ).value;


    if (complaint.trim() === "") {


        alert(
            "Please describe the city problem first."
        );


        return;

    }


    const resultBox =

        document.getElementById(
            "result"
        );


    resultBox.innerHTML = `

        <div class="result-card">

            <h2>
                🧠 AI AGENT ANALYZING...
            </h2>

            <p>
                Scanning complaint patterns...
            </p>

            <p>
                Detecting category and priority...
            </p>

            <p>
                Finding responsible department...
            </p>

        </div>

    `;


    const response = await fetch(

        "/analyze",

        {

            method: "POST",

            headers: {

                "Content-Type":
                    "application/json"

            },

            body: JSON.stringify({

                citizen_name:
                    citizenName,

                complaint:
                    complaint

            })

        }

    );


    const result =

        await response.json();


    if (result.error) {


        resultBox.innerHTML = `

            <div class="result-card">

                <h2>
                    ⚠️ Error
                </h2>

                <p>
                    ${result.error}
                </p>

            </div>

        `;


        return;

    }


    resultBox.innerHTML = `

        <div class="result-card">

            <h2>
                ⚡ AI ANALYSIS COMPLETE
            </h2>

            <p>
                <b>Complaint ID:</b>
                ${result.complaint_id}
            </p>

            <p>
                <b>Category:</b>
                ${result.category}
            </p>

            <p>
                <b>Priority:</b>
                ${result.priority}
            </p>

            <p>
                <b>
                    Assigned Department:
                </b>

                ${result.department}

            </p>

            <p>
                <b>
                    Detected Location:
                </b>

                ${result.location}

            </p>

            <p>
                <b>
                    AI Analysis:
                </b>

                ${result.ai_analysis}

            </p>

            <p>
                <b>
                    Recommended Action:
                </b>

                ${result.recommended_action}

            </p>

            <p>
                <b>
                    Status:
                </b>

                ${result.status}

            </p>

        </div>

    `;


    // UPDATE DASHBOARD

    loadStatistics();

}



// ---------------- LOAD STATISTICS ---------------- //

async function loadStatistics() {


    const response =

        await fetch(
            "/stats"
        );


    const data =

        await response.json();


    document.getElementById(

        "total-incidents"

    ).innerText = data.total;


    document.getElementById(

        "critical-alerts"

    ).innerText = data.critical;


    document.getElementById(

        "active-operations"

    ).innerText = data.active;


    document.getElementById(

        "resolved-complaints"

    ).innerText = data.resolved;

}



// LOAD STATISTICS WHEN PAGE OPENS

loadStatistics();