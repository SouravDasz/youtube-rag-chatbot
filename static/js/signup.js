const form = document.getElementById("signup-form");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const userData = {

        name: document.getElementById("name").value,

        email: document.getElementById("email").value,

        password: document.getElementById("password").value,
        confirm_password: document.getElementById("confirm_password").value
    };

    const response = await fetch("/account/signup", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(userData)

    });

    const result = await response.json();

    alert(result.message)

});