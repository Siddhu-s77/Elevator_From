document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('elevatorForm');
    const successMessage = document.getElementById('successMessage');

    form.addEventListener('submit', function(e) {
        e.preventDefault();

        // Validate form
        if (!form.checkValidity()) {
            form.reportValidity();
            return;
        }

        // Get form data
        const formData = new FormData(form);
        const data = {};
        formData.forEach((value, key) => {
            data[key] = value;
        });

        // Log form data (in a real application, you would send this to a server)
        console.log('Form submitted with data:', data);

        // Hide form and show success message
        form.style.display = 'none';
        successMessage.classList.remove('hidden');

        // Optional: Scroll to success message
        successMessage.scrollIntoView({ behavior: 'smooth', block: 'center' });

        // Optional: Reset form after 5 seconds (for demo purposes)
        // setTimeout(() => {
        //     form.reset();
        //     form.style.display = 'block';
        //     successMessage.classList.add('hidden');
        // }, 5000);
    });

    // Phone number formatting
    const phoneInput = document.getElementById('phone');
    phoneInput.addEventListener('input', function(e) {
        let value = e.target.value.replace(/\D/g, '');
        if (value.length > 0) {
            if (value.length <= 3) {
                value = `(${value}`;
            } else if (value.length <= 6) {
                value = `(${value.slice(0, 3)}) ${value.slice(3)}`;
            } else {
                value = `(${value.slice(0, 3)}) ${value.slice(3, 6)}-${value.slice(6, 10)}`;
            }
        }
        e.target.value = value;
    });

    // Add visual feedback for required fields
    const requiredInputs = form.querySelectorAll('[required]');
    requiredInputs.forEach(input => {
        input.addEventListener('blur', function() {
            if (this.value.trim() === '') {
                this.style.borderColor = '#e74c3c';
            } else {
                this.style.borderColor = '#4a90e2';
            }
        });

        input.addEventListener('input', function() {
            if (this.value.trim() !== '') {
                this.style.borderColor = '#4a90e2';
            }
        });
    });
});

