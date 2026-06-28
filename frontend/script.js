document.addEventListener('DOMContentLoaded', () => {
    // Intersection Observer for scroll animations
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.15
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                // Optional: Stop observing once animated in
                // observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Select all elements with fade-in-up class
    const elementsToAnimate = document.querySelectorAll('.fade-in-up');
    elementsToAnimate.forEach(el => observer.observe(el));
    
    // Simulate initial page load animations
    setTimeout(() => {
        const initialElements = document.querySelectorAll('.hero .fade-in-up');
        initialElements.forEach(el => el.classList.add('visible'));
    }, 100);
});

async function triggerCall() {
    const callBtn = document.getElementById('callBtn');
    const originalText = callBtn.innerText;
    callBtn.innerText = "Calling...";
    callBtn.disabled = true;

    const phoneNumber = document.getElementById('phoneNumberInput').value;
    const callText = document.getElementById('callTextInput').value;
    
    try {
        const response = await fetch('http://localhost:8000/make_call', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                chatInput: callText || "Hello from Telugu AI Agent",
                phoneNumber: phoneNumber || null
            })
        });

        const data = await response.json();
        if (data.status === 'success') {
            alert('Call initiated successfully! Execution SID: ' + data.execution_sid);
        } else {
            alert('Failed to initiate call: ' + data.message);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while making the call.');
    } finally {
        callBtn.innerText = originalText;
        callBtn.disabled = false;
    }
}
