
const menuToggle = document.getElementById("menuToggle");
const navigation = document.querySelector(".navbar nav");

menuToggle.addEventListener("click", () => {
    navigation.classList.toggle("active");
});

document.querySelectorAll(".navbar nav a").forEach(link => {
    link.addEventListener("click", () => {
        navigation.classList.remove("active");
    });
});
