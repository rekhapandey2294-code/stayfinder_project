const button = document.getElementById("yearlyBtn");

if (button) {
    button.addEventListener("click", function () {
        const monthlyRent = Number(button.dataset.rent);
        const yearlyRent = monthlyRent * 12;

        document.getElementById("yearlyResult").textContent =
            "Yearly Rent: ₹" + yearlyRent;
    });
}
