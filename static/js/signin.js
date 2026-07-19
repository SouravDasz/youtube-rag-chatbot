const form = document.getElementById("signin-form");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const userData = {
        email: document.getElementById("email").value,
        password: document.getElementById("password").value
    };

    const response = await fetch("/account/signin", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        credentials: "same-origin",

        body: JSON.stringify(userData)

    });

    const result = await response.json();

    if (response.ok) {

        showToast(result.message, "success");

        setTimeout(() => {
            window.location.href = "/";
        }, 1500);

    } else {

        showToast(result.detail, "error");

    }

});