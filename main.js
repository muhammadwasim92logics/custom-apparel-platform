const formButton = document.querySelector(".quote-form .btn-submit");

if (formButton) {
  formButton.addEventListener("click", function () {
    const name = document.getElementById("name");
    const button = this;

    if (name && name.value.trim().length > 0) {
      button.textContent = "Request Sent";
      button.disabled = true;
      button.style.opacity = "0.82";
      return;
    }

    button.textContent = "Send My Request →";
  });
}
