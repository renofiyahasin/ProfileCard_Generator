// Small progressive enhancement: keep the bio character counter updated
// and replace a broken profile image with the user's initial.
document.addEventListener("DOMContentLoaded", () => {
  const bioField = document.getElementById("bio");
  const bioCount = document.getElementById("bio-count");

  if (bioField && bioCount) {
    const updateCount = () => {
      bioCount.textContent = `${bioField.value.length} / 300`;
    };
    bioField.addEventListener("input", updateCount);
    updateCount();
  }

  document.querySelectorAll(".profile-image").forEach((image) => {
    image.addEventListener("error", () => {
      const fallback = document.createElement("div");
      fallback.className = "avatar-fallback";
      fallback.textContent = image.dataset.initial || "?";
      image.replaceWith(fallback);
    }, { once: true });
  });
});
