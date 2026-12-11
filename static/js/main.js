document.addEventListener('DOMContentLoaded', function () {
    // Auto-dismiss flash alerts after 6 seconds
    document.querySelectorAll('.hh-auto-dismiss').forEach(function (alertEl) {
        setTimeout(function () {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alertEl);
            if (bsAlert) {
                bsAlert.close();
            }
        }, 6000);
    });
});
