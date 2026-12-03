// Progressive enhancement only: every page works without JavaScript.
(function () {
  // Import page: read a chosen .json file into the textarea (no upload parsing needed on the server).
  document.querySelectorAll("input[type=file][data-target]").forEach(function (input) {
    var wrapper = input.closest(".js-only");
    if (wrapper) wrapper.hidden = false;
    input.addEventListener("change", function () {
      var file = input.files && input.files[0];
      var target = document.getElementById(input.dataset.target);
      if (!file || !target) return;
      var reader = new FileReader();
      reader.onload = function () { target.value = String(reader.result); };
      reader.readAsText(file);
    });
  });
  // Assignment form: show only the sections of the chosen course.
  var course = document.getElementById("course_id");
  var section = document.getElementById("section_id");
  if (course && section) {
    var sync = function () {
      section.querySelectorAll("optgroup").forEach(function (g) {
        var match = g.dataset.courseId === course.value;
        g.hidden = !match;
        g.disabled = !match;
      });
      var chosen = section.selectedOptions[0];
      if (chosen && chosen.parentElement.tagName === "OPTGROUP" && chosen.parentElement.disabled) section.value = "";
    };
    course.addEventListener("change", sync);
    sync();
  }
  // Move focus to an error summary so screen-reader users hear it.
  var summary = document.querySelector(".error-summary");
  if (summary) summary.focus();
})();
