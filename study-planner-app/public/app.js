// Progressive enhancement only: every page works without JavaScript.
(function () {
  // Import page: a chosen or dropped .json file is read into the textarea and sent to the preview
  // (no multipart upload parsing is needed on the server). Without JavaScript, paste the JSON instead.
  document.querySelectorAll("input[type=file][data-target]").forEach(function (input) {
    var wrapper = input.closest(".js-only");
    var target = document.getElementById(input.dataset.target);
    var form = input.form;
    var status = wrapper && wrapper.querySelector(".dz-status");
    if (!target || !form) return;
    if (wrapper) wrapper.hidden = false;
    var paste = form.querySelector("[data-paste]");
    if (paste && !target.value.trim()) paste.open = false; // the drop zone is the main path when JS runs
    var load = function (file) {
      if (!file) return;
      if (status) status.textContent = "Reading " + file.name + "…";
      var reader = new FileReader();
      reader.onload = function () {
        target.value = String(reader.result);
        if (input.hasAttribute("data-autosubmit")) {
          if (status) status.textContent = "Checking " + file.name + "…";
          form.requestSubmit ? form.requestSubmit() : form.submit();
        }
      };
      reader.readAsText(file);
    };
    input.addEventListener("change", function () { load(input.files && input.files[0]); });
    if (wrapper) {
      // The whole drop zone accepts a file. A counter avoids flicker when the pointer crosses child elements.
      var depth = 0;
      var hasFiles = function (e) { return e.dataTransfer && Array.prototype.indexOf.call(e.dataTransfer.types || [], "Files") !== -1; };
      wrapper.addEventListener("dragenter", function (e) {
        if (!hasFiles(e)) return;
        e.preventDefault();
        depth++;
        wrapper.classList.add("is-over");
      });
      wrapper.addEventListener("dragover", function (e) {
        if (!hasFiles(e)) return;
        e.preventDefault();
        e.dataTransfer.dropEffect = "copy";
      });
      wrapper.addEventListener("dragleave", function () {
        depth = Math.max(0, depth - 1);
        if (!depth) wrapper.classList.remove("is-over");
      });
      wrapper.addEventListener("drop", function (e) {
        e.preventDefault();
        e.stopPropagation();
        depth = 0;
        wrapper.classList.remove("is-over");
        load(e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]);
      });
      // A file dropped next to the zone must not make the browser open it in place of the page.
      window.addEventListener("dragover", function (e) { if (hasFiles(e)) { e.preventDefault(); e.dataTransfer.dropEffect = "none"; } });
      window.addEventListener("drop", function (e) { if (hasFiles(e)) e.preventDefault(); });
    }
  });
  // Import preview: shown in the page without JavaScript; with JavaScript it becomes a modal dialog.
  var preview = document.getElementById("import-preview");
  if (preview && typeof preview.showModal === "function") {
    preview.close();
    preview.showModal();
    if (window.history && history.replaceState) history.replaceState(null, "", "/import");
    preview.querySelectorAll("[data-close-dialog]").forEach(function (el) {
      el.addEventListener("click", function (e) { e.preventDefault(); preview.close(); });
    });
    // Exclude toggles: show how many items are excluded; Import is disabled when every course is excluded.
    var exCount = preview.querySelector(".ex-count");
    var importButton = preview.querySelector(".preview-actions button[type=submit]");
    var syncExcludes = function () {
      var boxes = preview.querySelectorAll("input[name=exclude]");
      var checked = preview.querySelectorAll("input[name=exclude]:checked").length;
      var courses = preview.querySelectorAll(".preview-course > .ex-toggle input");
      var coursesOut = preview.querySelectorAll(".preview-course > .ex-toggle input:checked").length;
      var allOut = courses.length > 0 && coursesOut === courses.length;
      if (exCount) exCount.textContent = allOut ? "Everything is excluded" : checked ? checked + " excluded" : "";
      if (importButton) importButton.disabled = allOut;
      return boxes;
    };
    preview.addEventListener("change", function (e) { if (e.target.name === "exclude") syncExcludes(); });
    syncExcludes();
    preview.addEventListener("close", function () {
      var chooser = document.getElementById("import_file");
      var status = document.querySelector(".dz-status");
      if (status) status.textContent = "Import cancelled. Nothing was changed.";
      if (chooser) chooser.focus();
    });
  }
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
  // Policy links open their text in a modal dialog. Without JavaScript the link opens the page in a new tab.
  document.querySelectorAll("a[data-dialog]").forEach(function (link) {
    var dialog = document.getElementById(link.dataset.dialog);
    if (!dialog || typeof dialog.showModal !== "function") return;
    link.setAttribute("aria-haspopup", "dialog");
    link.addEventListener("click", function (e) {
      e.preventDefault();
      dialog.returnValue = "";
      dialog.showModal();
    });
    dialog.addEventListener("click", function (e) { if (e.target === dialog) dialog.close(); }); // backdrop click
    dialog.addEventListener("close", function () {
      var box = link.closest(".checkbox") && link.closest(".checkbox").querySelector("input[type=checkbox]");
      if (box && dialog.returnValue === "accept" && !box.checked) {
        box.checked = true;
        box.dispatchEvent(new Event("change", { bubbles: true }));
      }
      link.focus();
    });
  });
  // Registration: keep "Create simulated account" disabled until the form is valid. The rules mirror the
  // server (src/app.js), which still validates every request, so the form also works without JavaScript.
  var register = document.getElementById("register-form");
  if (register) {
    var nameInput = register.querySelector("#display_name");
    var accept = register.querySelector("#accept_privacy");
    var submit = register.querySelector("button[type=submit]");
    var readyHint = document.getElementById("register_ready_hint");
    var NAME_RE = /^[\p{L}\p{N} .'-]+$/u;
    var update = function () {
      var name = nameInput.value.trim().replace(/\s+/g, " ");
      var ok = name.length >= 2 && name.length <= 40 && name.indexOf("@") === -1 && NAME_RE.test(name) && accept.checked;
      submit.disabled = !ok;
      if (readyHint) readyHint.hidden = ok;
    };
    nameInput.addEventListener("input", update);
    accept.addEventListener("change", update);
    update();
  }
  // Move focus to an error summary so screen-reader users hear it.
  var summary = document.querySelector(".error-summary");
  if (summary) summary.focus();
})();
