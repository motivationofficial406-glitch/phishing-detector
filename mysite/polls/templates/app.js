(function () {
  var form = document.getElementById('check-form');
  var address = document.getElementById('name');
  var note = document.getElementById('autofill-note');
  var submit = document.getElementById('submit');
  var WORDS = ['secure', 'account', 'webscr', 'login', 'ebayisapi', 'signin', 'banking', 'confirm'];

  function count(text, ch) { return text.split(ch).length - 1; }

  // Estimate the four address-based values; the user can still edit them.
  document.getElementById('autofill').addEventListener('click', function () {
    var url = address.value.trim();
    if (!url) {
      note.textContent = 'Enter a website address first.';
      address.focus();
      return;
    }
    var path = url.replace(/^[a-z][a-z0-9+.-]*:\/\//i, '').split(/[?#]/)[0];
    var lower = url.toLowerCase();
    form.elements.NumDots.value = count(url, '.');
    form.elements.PathLevel.value = Math.min(18, path.split('/').slice(1).filter(Boolean).length);
    form.elements.NumDash.value = Math.min(60, count(url, '-'));
    form.elements.NumSensitiveWords.value = Math.min(5, WORDS.reduce(function (n, w) { return n + count(lower, w); }, 0));
    note.textContent = 'Filled from the address. Check the values below.';
  });

  // Keep each slider and its number box in step.
  document.querySelectorAll('input[type=range]').forEach(function (slider) {
    var box = document.getElementById(slider.dataset.for);
    slider.value = box.value || 0;
    slider.addEventListener('input', function () { box.value = slider.value; });
    box.addEventListener('input', function () { slider.value = box.value || 0; });
  });

  form.addEventListener('submit', function () {
    submit.disabled = true;
    submit.textContent = 'Checking…';
  });
  // Re-enable the button if the page is restored with the Back button.
  window.addEventListener('pageshow', function () {
    submit.disabled = false;
    submit.textContent = 'Check website';
  });

  var verdict = document.getElementById('verdict');
  if (verdict) verdict.focus();
})();
