document.getElementById('predictBtn').addEventListener('click', async () => {
    const emailInput = document.getElementById('emailInput').value.trim();
    if (!emailInput) {
        alert("Please paste some text first.");
        return;
    }

    const btn = document.getElementById('predictBtn');
    const btnText = btn.querySelector('.btn-text');
    const spinner = document.getElementById('spinner');
    const resultCard = document.getElementById('resultCard');
    const resultTitle = document.getElementById('resultTitle');
    const resultDesc = document.getElementById('resultDesc');

    // UI Loading State
    btn.disabled = true;
    btnText.classList.add('hidden');
    spinner.classList.remove('hidden');
    
    // Hide previous results smoothly
    resultCard.classList.add('hidden');
    // Remove previous classes
    resultCard.classList.remove('spam', 'ham');
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: emailInput })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Restore UI
            btn.disabled = false;
            btnText.classList.remove('hidden');
            spinner.classList.add('hidden');

            // Set result info
            if (data.is_spam) {
                resultCard.classList.add('spam');
                resultTitle.textContent = "🚨 It's SPAM!";
                resultDesc.textContent = "This message demonstrates strong characteristics of unsolicited spam.";
            } else {
                resultCard.classList.add('ham');
                resultTitle.textContent = "🛡️ Looks Safe!";
                resultDesc.textContent = "This message appears to be legitimate (HAM).";
            }
            
            // Show new results
            resultCard.classList.remove('hidden');
            
        } else {
            alert(data.error || "An error occurred.");
            btn.disabled = false;
            btnText.classList.remove('hidden');
            spinner.classList.add('hidden');
        }
    } catch (error) {
        alert("Could not connect to the server.");
        btn.disabled = false;
        btnText.classList.remove('hidden');
        spinner.classList.add('hidden');
    }
});
