const menu = document.querySelector('.menu');

menu?.addEventListener('click', ()=>{
    const isEnabled = menu.getAttribute('aria-expanded')==='true';
    menu.setAttribute('aria-expanded', `${!isEnabled}`);
});