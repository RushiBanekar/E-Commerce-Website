document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('.equipment-card button').forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const card = btn.closest('.equipment-card');
            const img = card.querySelector('img');
            const equipmentName = document.querySelector('h4').innerText.trim();
            // Try to get sport from a data attribute on body, fallback to url or template variable
            let sportName = document.body.getAttribute('data-sport');
            if (!sportName) {
                // Try to get from URL: /sport/<sport_name>/...
                const match = window.location.pathname.match(/\/sport\/([a-zA-Z0-9_]+)/);
                sportName = match ? match[1] : '';
            }
            sportName = sportName.charAt(0).toUpperCase() + sportName.slice(1).toLowerCase();
            let imgSrc = img ? img.src : '';
            fetch('/add_to_cart', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    equipment: equipmentName,
                    sport: sportName,
                    img: imgSrc
                })
            })
            .then(res => res.json())
            .then(data => {
                btn.innerText = 'Added to cart';
                btn.disabled = true;
                setTimeout(() => {
                    btn.innerText = 'Add to Cart';
                    btn.disabled = false;
                }, 1600);
            })
            .catch(() => {
                btn.innerText = 'Error';
                btn.disabled = false;
            });
        });
    });
});
