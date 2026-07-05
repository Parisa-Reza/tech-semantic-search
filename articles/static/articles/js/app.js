async function searchArticles() {
    const query = document.getElementById("searchBox").value.trim();
    const resultsDiv = document.getElementById("results");

    if (!query) {
        resultsDiv.innerHTML = "";
        return;
    }

    const response = await fetch(`/api/articles/search/?q=${encodeURIComponent(query)}`);
    const data = await response.json();

    resultsDiv.innerHTML = "";

    if (!response.ok) {
        resultsDiv.innerHTML = `<p class="message">No results to show.</p>`;
        return;
    }

    data.forEach(article => {
        const div = document.createElement("div");
        div.className = "card";

        div.innerHTML = `
            <h3>${article.title}</h3>
            <p>${article.content}</p>
            <p><strong>Cosine Distance:</strong> ${article.distance}</p>
        `;

        resultsDiv.appendChild(div);
    });
}

function refreshArticles() {
    document.getElementById("searchBox").value = "";
    document.getElementById("results").innerHTML = "";
}
