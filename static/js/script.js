// Section switcher
function showSection(name) {
    ['home', 'predictor', 'about'].forEach(function(s) {
        var sec = document.getElementById('section-' + s);
        if (sec) sec.classList.toggle('active', s === name);
        var btn = document.getElementById('nav-' + s);
        if (btn) btn.classList.toggle('active', s === name);
    });
    window.scrollTo({ top: 0, behavior: 'instant' });
}

// Part-time job: sync checkbox state to hidden field
document.addEventListener('DOMContentLoaded', function() {
    var ptjCheck  = document.getElementById('part_time_job_check');
    var ptjHidden = document.getElementById('ptj-hidden');
    if (ptjCheck && ptjHidden) {
        ptjCheck.addEventListener('change', function() {
            ptjHidden.value = this.checked ? 'Yes' : 'No';
        });
    }

    // Loading state: disable button on submit to prevent double-submit
    var predictForm = document.getElementById('predict-form');
    var predictBtn  = document.getElementById('predict-btn');
    if (predictForm && predictBtn) {
        predictForm.addEventListener('submit', function() {
            predictBtn.disabled = true;
            predictBtn.textContent = 'Analyzing profile…';
        });
    }

    // Auto-navigate: if Flask returned a result or error, show Predictor section
    var hasResult = document.getElementById('result-panel');
    var hasError  = document.getElementById('error-alert');
    if (hasResult || hasError) {
        showSection('predictor');
        if (hasResult) {
            setTimeout(function() {
                hasResult.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            }, 150);
        }
    }
});
