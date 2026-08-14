document.addEventListener("DOMContentLoaded", function () {
  var link = document.getElementById("tg-btn");
  if (link) {
    var handle = link.getAttribute("href").replace("https://t.me/", "").replace(/\?.*/, "");
    var href = "https://t.me/" + handle + "?text=" + encodeURIComponent(
      "Hi! I need: [describe your task]"
    );
    link.href = href;
  }
});
