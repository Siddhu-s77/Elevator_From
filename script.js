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

    // Region dropdown - show/hide Other input field
    const regionSelect = document.getElementById('region');
    const regionOtherInput = document.getElementById('regionOther');
    if (regionSelect && regionOtherInput) {
        regionSelect.addEventListener('change', function() {
            if (this.value === 'other') {
                regionOtherInput.classList.remove('hidden');
                regionOtherInput.setAttribute('required', 'required');
            } else {
                regionOtherInput.classList.add('hidden');
                regionOtherInput.removeAttribute('required');
                regionOtherInput.value = '';
            }
        });
    }

    // Contact number formatting
    const contactInput = document.getElementById('customerContact');
    if (contactInput) {
        contactInput.addEventListener('input', function(e) {
        let value = e.target.value.replace(/\D/g, '');
        e.target.value = value;
    });
    }

    // Add visual feedback for required fields
    const requiredInputs = form.querySelectorAll('[required]');
    requiredInputs.forEach(input => {
        input.addEventListener('blur', function() {
            if (this.type === 'radio') {
                // For radio buttons, check if any in the group is selected
                const radioGroup = form.querySelectorAll(`input[name="${this.name}"]`);
                const isSelected = Array.from(radioGroup).some(radio => radio.checked);
                if (!isSelected) {
                    radioGroup.forEach(radio => {
                        radio.style.outline = '2px solid #e74c3c';
                    });
                } else {
                    radioGroup.forEach(radio => {
                        radio.style.outline = '';
                    });
                }
            } else {
            if (this.value.trim() === '') {
                this.style.borderColor = '#e74c3c';
            } else {
                    this.style.borderColor = '#7b2cbf';
                }
            }
        });

        if (input.type !== 'radio') {
        input.addEventListener('input', function() {
            if (this.value.trim() !== '') {
                    this.style.borderColor = '#7b2cbf';
            }
            });
        }
    });

    // Handle radio button selection
    const radioButtons = form.querySelectorAll('input[type="radio"]');
    radioButtons.forEach(radio => {
        radio.addEventListener('change', function() {
            const radioGroup = form.querySelectorAll(`input[name="${this.name}"]`);
            radioGroup.forEach(r => {
                r.style.outline = '';
            });
        });
    });
});
