//  window.onscroll = function () {
//     var scrolled = window.pageYOffset || document.documentElement.scrollTop,
//             topBtn = document.getElementById('topBtn');
//         if (scrolled > 300 ) {
//         topBtn.classList.add('visible'); }
//         else { topBtn.classList.remove('visible');}
//     }




const topBtn = document.getElementById('topBtn');

window.onscroll = function () {
    if (window.scrollY > 300) {
        topBtn.classList.add('visible');
    } else {
        topBtn.classList.remove('visible');
    }
};

topBtn.addEventListener('click', function(e){
    e.preventDefault();
    window.scrollTo({ top: 0, behavior: 'smooth' });
});

