// Año del footer y ojos que siguen el cursor. La página funciona completa sin este archivo.
document.getElementById('anio').textContent = new Date().getFullYear();

if (matchMedia('(hover: hover) and (prefers-reduced-motion: no-preference)').matches) {
  const eyes = [...document.querySelectorAll('.iris')];
  let frame;
  addEventListener('pointermove', ({ clientX, clientY }) => {
    cancelAnimationFrame(frame);
    frame = requestAnimationFrame(() => eyes.forEach(iris => {
      const box = iris.ownerSVGElement.getBoundingClientRect();
      const x = clientX - box.left - box.width / 2, y = clientY - box.top - box.height / 2;
      const reach = Math.min(1, Math.hypot(x, y) / 300), angle = Math.atan2(y, x);
      iris.style.transform = `translate(${Math.cos(angle) * reach * 24}px, ${Math.sin(angle) * reach * 11}px)`;
    }));
  }, { passive: true });
}
