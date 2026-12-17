const API_URL = "http://127.0.0.1:8000/interpolate";


// Dodawanie punktu
function addPoint() {

    const container = document.getElementById("points");

    const div = document.createElement("div");

    div.className = "point";

    div.innerHTML = `
        <input type="number" placeholder="X">
        <input type="number" placeholder="Y">
        <button onclick="removePoint(this)">Usuń</button>
    `;

    container.appendChild(div);
}


// Usuwanie punktu
function removePoint(button) {

    const container = document.getElementById("points");

    if (container.children.length <= 3) {

        alert("Musisz pozostawić minimum 3 punkty");

        return;
    }

    button.parentElement.remove();
}


// Pobieranie punktów z formularza
function getPoints() {

    const rows = document.querySelectorAll(".point");

    const points = [];

    rows.forEach(row => {

        const inputs = row.querySelectorAll("input");

        const x = Number(inputs[0].value);
        const y = Number(inputs[1].value);

        if (
            inputs[0].value.trim() === "" ||
            inputs[1].value.trim() === "" ||
            !Number.isFinite(x) ||
            !Number.isFinite(y)
        ) {
            throw new Error("Wprowadź poprawne współrzędne");
        }

        points.push({ x, y });

    });

    return points;
}


// Główna funkcja interpolacji
async function interpolate() {

    const error = document.getElementById("error");

    error.textContent = "";

    try {

        const points = getPoints();

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                points: points,

                samples: 300

            })

        });

        const result = await response.json();

        if (!response.ok) {

            throw new Error(
                result.detail || "Błąd interpolacji"
            );

        }

        // Rysowanie wykresu
        drawChart(
            result.x,
            result.y,
            points
        );

    }
    catch (e) {

        error.textContent = e.message;

    }

}


// Rysowanie wykresu
function drawChart(x, y, originalPoints) {

    const canvas = document.getElementById("chart");

    const ctx = canvas.getContext("2d");

    const width = canvas.width;
    const height = canvas.height;

    ctx.clearRect(0, 0, width, height);


    // Zakres danych
    const allX = [
        ...x,
        ...originalPoints.map(p => p.x)
    ];

    const allY = [
        ...y,
        ...originalPoints.map(p => p.y)
    ];

    const minX = Math.min(...allX);
    const maxX = Math.max(...allX);

    const minY = Math.min(...allY);
    const maxY = Math.max(...allY);


    // Margines
    const margin = 50;

    const rangeX = maxX - minX || 1;
    const rangeY = maxY - minY || 1;


    // Przeliczanie współrzędnych
    function scaleX(value) {

        return margin +
            ((value - minX) / rangeX) *
            (width - 2 * margin);

    }

    function scaleY(value) {

        return height - margin -
            ((value - minY) / rangeY) *
            (height - 2 * margin);

    }


    // Osie
    ctx.beginPath();

    ctx.strokeStyle = "#333";

    ctx.lineWidth = 1;

    ctx.moveTo(margin, margin);

    ctx.lineTo(margin, height - margin);

    ctx.lineTo(width - margin, height - margin);

    ctx.stroke();


    // Krzywa interpolacyjna
    ctx.beginPath();

    ctx.strokeStyle = "#007bff";

    ctx.lineWidth = 3;

    for (let i = 0; i < x.length; i++) {

        const px = scaleX(x[i]);

        const py = scaleY(y[i]);

        if (i === 0) {

            ctx.moveTo(px, py);

        } else {

            ctx.lineTo(px, py);

        }

    }

    ctx.stroke();


    // Oryginalne punkty
    ctx.fillStyle = "#e63946";

    originalPoints.forEach(point => {

        const px = scaleX(point.x);

        const py = scaleY(point.y);

        ctx.beginPath();

        ctx.arc(px, py, 6, 0, 2 * Math.PI);

        ctx.fill();

    });

}
