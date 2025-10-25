function showReminder(message) {
    const popup = document.getElementById('reminder-popup');
    const msg = document.getElementById('reminder-message');
    msg.textContent = message;
    popup.classList.remove('hidden');

    // Remove after 5 seconds
    setTimeout(() => {
        popup.classList.add('hidden');
    }, 5000);
}

// Example trigger
// showReminder("You have an appointment in 1 hour!");
