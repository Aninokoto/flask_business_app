function toggleMenu() {
    const navLinks = document.getElementById('navLinks');
    navLinks.classList.toggle('active');
}

// Close menu when a link is clicked
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', () => {
        document.getElementById('navLinks').classList.remove('active');
    });
});

// Updated Modal Function - Roblox Style
function openModal(title, price, description, img1, img2, img3) {
    const modal = document.getElementById('productModal');
    document.getElementById('modalTitle').textContent = title;
    document.getElementById('modalPrice').textContent = price;
    document.getElementById('modalDescription').textContent = description;
    
    // Set main image and thumbnails
    document.getElementById('mainImage').src = img1;
    document.getElementById('thumb1').src = img1;
    document.getElementById('thumb2').src = img2;
    document.getElementById('thumb3').src = img3;
    
    modal.style.display = 'block';
}

// Change main image when thumbnail is clicked
function changeMainImage(thumbId) {
    const thumbSrc = document.getElementById(thumbId).src;
    document.getElementById('mainImage').src = thumbSrc;
}

function closeModal() {
    const modal = document.getElementById('productModal');
    modal.style.display = 'none';
}

// Close modal when clicking outside of it
window.onclick = function(event) {
    const modal = document.getElementById('productModal');
    if (event.target == modal) {
        modal.style.display = 'none';
    }
}
