
// Smooth scroll for anchor links
document.addEventListener("DOMContentLoaded", function(){
  document.querySelectorAll('a[href^="#"]').forEach(function(anchor){
    anchor.addEventListener("click", function(e){
      e.preventDefault();
      var target = document.querySelector(this.getAttribute("href"));
      if(target) target.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  // Simple reveal on scroll
  var sections = document.querySelectorAll(".section, .hero");
  function reveal(){
    var windowHeight = window.innerHeight;
    sections.forEach(function(s){
      var top = s.getBoundingClientRect().top;
      if(top < windowHeight - 80){
        s.style.opacity = 1;
        s.style.transform = "none";
      } else {
        s.style.opacity = 0.9;
        s.style.transform = "translateY(6px)";
      }
    });
  }
  window.addEventListener("scroll", reveal);
  reveal();
});
