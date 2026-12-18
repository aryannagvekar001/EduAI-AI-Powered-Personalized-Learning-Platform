document.addEventListener("DOMContentLoaded", () => {
  // Mobile sidebar toggle
  const toggleBtn = document.getElementById("sidebarToggle");
  const sidebar = document.getElementById("sidebar");
  if (toggleBtn && sidebar) {
    toggleBtn.addEventListener("click", () => {
      sidebar.classList.toggle("open");
    });
  }

  // Text-to-Speech helper for accessibility
  window.speakText = function (text) {
    if (!("speechSynthesis" in window)) {
      alert("Text-to-Speech is not supported in your browser.");
      return;
    }
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.rate = 0.98;
    window.speechSynthesis.speak(utterance);
  };

  window.stopSpeech = function () {
    if ("speechSynthesis" in window) {
      window.speechSynthesis.cancel();
    }
  };
});
