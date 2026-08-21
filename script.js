const jobDescription = document.getElementById("jobDescription");

jobDescription.addEventListener("input", function() {
    document.getElementById("charCount").textContent =
        this.value.length;
});


function scrollToAnalyzer() {

    document
        .getElementById("analyzer")
        .scrollIntoView({
            behavior: "smooth"
        });
}


function handleFile() {

    const input = document.getElementById("resumeInput");
    const fileName = document.getElementById("fileName");

    if (input.files.length > 0) {

        fileName.textContent =
            input.files[0].name;
    }
}


async function analyzeResume() {

    const resumeInput =
        document.getElementById("resumeInput");

    const jobDescription =
        document.getElementById("jobDescription").value;

    if (!resumeInput.files.length) {

        alert("Please upload your resume first.");

        return;
    }

    if (!jobDescription.trim()) {

        alert("Please enter a job description.");

        return;
    }


    const loading =
        document.getElementById("loading");

    loading.classList.remove("hidden");


    // Upload resume

    const formData = new FormData();

    formData.append(
        "resume",
        resumeInput.files[0]
    );


    try {

        const uploadResponse =
            await fetch("/upload", {
                method: "POST",
                body: formData
            });


        const uploadResult =
            await uploadResponse.json();


        if (!uploadResult.success) {

            alert(uploadResult.message);

            loading.classList.add("hidden");

            return;
        }


        // Analyze job

        const response =
            await fetch("/analyze", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    job_description: jobDescription
                })
            });


        const data =
            await response.json();


        if (!data.success) {

            alert(data.message);

            loading.classList.add("hidden");

            return;
        }


        displayResults(data.result);


    } catch (error) {

        console.error(error);

        alert(
            "Something went wrong. Please try again."
        );

    }


    loading.classList.add("hidden");
}


function displayResults(result) {

    document
        .getElementById("results")
        .classList.remove("hidden");


    document
        .getElementById("score")
        .textContent = result.score;


    document
        .getElementById("scoreCircle")
        .textContent = result.score + "%";


    const matched =
        document.getElementById("matchedSkills");

    matched.innerHTML = "";


    result.matched_skills.forEach(skill => {

        const element =
            document.createElement("span");

        element.className = "skill";

        element.textContent = "✓ " + skill;

        matched.appendChild(element);
    });


    const missing =
        document.getElementById("missingSkills");

    missing.innerHTML = "";


    result.missing_skills.forEach(skill => {

        const element =
            document.createElement("span");

        element.className =
            "skill missing";

        element.textContent = "✗ " + skill;

        missing.appendChild(element);
    });


    fillList(
        "strengths",
        result.strengths
    );


    fillList(
        "recommendations",
        result.recommendations
    );


    document
        .getElementById("results")
        .scrollIntoView({
            behavior: "smooth"
        });
}


function fillList(id, items) {

    const list =
        document.getElementById(id);

    list.innerHTML = "";

    items.forEach(item => {

        const li =
            document.createElement("li");

        li.textContent = item;

        list.appendChild(li);
    });
}


function generateQuestions() {

    const questions = [

        "Tell me about yourself and your technical background.",

        "Explain one of the projects mentioned in your resume.",

        "What is a REST API and how have you used one?",

        "What is the difference between SQL and NoSQL databases?",

        "How would you deploy a Python web application?",

        "How do you debug an application when an API fails?",

        "What is Git and why is version control important?",

        "How would you improve the performance of a backend application?"
    ];


    const container =
        document.getElementById("questions");

    container.innerHTML =
        "<h3>Likely Interview Questions</h3>";


    questions.forEach((question, index) => {

        const div =
            document.createElement("div");

        div.className = "question";

        div.textContent =
            `${index + 1}. ${question}`;

        container.appendChild(div);
    });


    container.classList.remove("hidden");
}