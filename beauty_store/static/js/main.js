
const testimonials = [
    {
        image: "/static/images/customer1.jpg",
        text: "Finally, a premium cream that actually controls my oil without making my skin dry. My face stays matte even in humid weather!",
        name: "- Priya S., Chennai"
    },
    {
        image: "/static/images/customer2.jpg",
        text: "This serum made my skin feel soft, fresh and glowing within a week. I really loved the texture and finish.",
        name: "- Divya R., Salem"
    },
    {
        image: "/static/images/customer3.jpg",
        text: "The products look premium and the quality is amazing. My makeup stays smooth for hours without feeling heavy.",
        name: "- Ananya M., Coimbatore"
    }
];

let currentTestimonial = 0;

function showTestimonial(index){
    document.getElementById("testimonial-image").src = testimonials[index].image;
    document.getElementById("testimonial-text").innerText = testimonials[index].text;
    document.getElementById("testimonial-name").innerText = testimonials[index].name;
}

function nextTestimonial(){
    currentTestimonial = (currentTestimonial + 1) % testimonials.length;
    showTestimonial(currentTestimonial);
}

function prevTestimonial(){
    currentTestimonial = (currentTestimonial - 1 + testimonials.length) % testimonials.length;
    showTestimonial(currentTestimonial);
}

setInterval(() => {
    nextTestimonial();
}, 4000);



document.addEventListener("DOMContentLoaded", function () {
    const autoFillInputs = document.querySelectorAll("#full_name, #email, #mobile, #message");

    autoFillInputs.forEach((field) => {
        field.addEventListener("focus", function () {
            if (this.value.trim() === "") {
                const defaultValue = this.getAttribute("data-default");
                if (defaultValue) {
                    this.value = defaultValue;
                }
            }
        });
    });
});



// document.addEventListener("DOMContentLoaded", function () {
//     const heroSlides = document.querySelectorAll(".hero-slide");
//     let heroIndex = 0;

//     function showHeroSlide(index) {
//         heroSlides.forEach((slide) => slide.classList.remove("active"));
//         if (heroSlides[index]) {
//             heroSlides[index].classList.add("active");
//         }
//     }

//     window.nextHeroSlide = function () {
//         if (!heroSlides.length) return;
//         heroIndex = (heroIndex + 1) % heroSlides.length;
//         showHeroSlide(heroIndex);
//     };

//     window.prevHeroSlide = function () {
//         if (!heroSlides.length) return;
//         heroIndex = (heroIndex - 1 + heroSlides.length) % heroSlides.length;
//         showHeroSlide(heroIndex);
//     };

//     if (heroSlides.length > 1) {
//         setInterval(nextHeroSlide, 3500);
//     }
// });


const paymentOptions = document.querySelectorAll('.payment-option');
const cardFields = document.getElementById('card-fields');

paymentOptions.forEach(option => {
    option.addEventListener('click', function () {
        paymentOptions.forEach(item => item.classList.remove('active'));
        this.classList.add('active');

        const selectedValue = this.querySelector('input').value;

        if (selectedValue === 'card') {
            cardFields.style.display = 'block';
        } else {
            cardFields.style.display = 'none';
        }
    });
});


