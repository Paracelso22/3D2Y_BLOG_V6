// === CHATBOT 3D2Y BLOG ===
// Chatbot integrado para responder preguntas básicas sobre el proyecto

// === REFERENCIAS A ELEMENTOS DEL DOM ===
const chatToggle = document.getElementById("chatToggle");
const chatContainer = document.getElementById("chatContainer");
const closeChat = document.getElementById("closeChat");
const messages = document.getElementById("messages");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");

// === FUNCIÓN: agregar mensaje al área ===
function addMessage(text, sender) {
  const div = document.createElement("div");
  div.classList.add("message", sender);
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight; // siempre baja al último mensaje
}

// === RESPUESTAS DEL BOT SOBRE EL PROYECTO 3D2Y BLOG ===
function botResponse(input) {
  const pregunta = input.toLowerCase();
  
  // Preguntas sobre tecnología
  if (pregunta.includes("tecnologia") || pregunta.includes("tecnologías") || pregunta.includes("desarrollo")) {
    return "Este proyecto está desarrollado con Django (Python), HTML, CSS, JavaScript y SQLite. Es un blog educativo sobre impresión 3D.";
  }
  
  // Preguntas sobre funcionalidades
  if (pregunta.includes("funcionalidad") || pregunta.includes("características") || pregunta.includes("qué hace")) {
    return "El blog permite crear, editar y gestionar posts sobre impresión 3D, con categorías, búsqueda, comentarios y panel de administración.";
  }
  
  // Preguntas sobre impresión 3D
  if (pregunta.includes("impresión") || pregunta.includes("3d") || pregunta.includes("filamento")) {
    return "La impresión 3D es una tecnología que crea objetos tridimensionales capa por capa. Usa materiales como PLA, ABS, PETG y otros filamentos.";
  }
  
  // Preguntas sobre el proyecto
  if (pregunta.includes("proyecto") || pregunta.includes("objetivo") || pregunta.includes("propósito")) {
    return "Este es un blog educativo sobre impresión 3D desarrollado como proyecto formativo. Su objetivo es compartir conocimiento sobre esta tecnología.";
  }
  
  // Preguntas sobre requerimientos
  if (pregunta.includes("requerimiento") || pregunta.includes("requisito") || pregunta.includes("necesita")) {
    return "Los requerimientos incluyen: Python 3.8+, Django 4.2+, navegador web moderno, y conocimientos básicos de impresión 3D para el contenido.";
  }
  
  // Preguntas sobre instalación
  if (pregunta.includes("instalar") || pregunta.includes("configurar") || pregunta.includes("ejecutar")) {
    return "Para ejecutar el proyecto: 1) Instalar dependencias con pip install -r requirements.txt, 2) Ejecutar migraciones, 3) Crear superusuario, 4) Ejecutar python manage.py runserver";
  }
  
  // Preguntas sobre Django
  if (pregunta.includes("django") || pregunta.includes("framework")) {
    return "Django es un framework web de Python que facilita el desarrollo rápido y seguro. Incluye ORM, autenticación, admin panel y muchas características útiles.";
  }
  
  // Preguntas sobre base de datos
  if (pregunta.includes("base de datos") || pregunta.includes("sqlite") || pregunta.includes("modelo")) {
    return "El proyecto usa SQLite como base de datos. Los modelos incluyen Post, Categoria, Comentario y Usuario, con relaciones entre ellos.";
  }
  
  // Preguntas sobre API
  if (pregunta.includes("api") || pregunta.includes("rest") || pregunta.includes("endpoint")) {
    return "El proyecto incluye una API REST con endpoints para posts, categorías y comentarios. Usa Django REST Framework para la serialización.";
  }
  
  // Preguntas sobre testing
  if (pregunta.includes("test") || pregunta.includes("prueba") || pregunta.includes("testing")) {
    return "El proyecto incluye tests automatizados para modelos, vistas y API. Se ejecutan con python manage.py test";
  }
  
  // Preguntas sobre documentación
  if (pregunta.includes("documentación") || pregunta.includes("manual") || pregunta.includes("ayuda")) {
    return "El proyecto incluye documentación técnica, manual de usuario, guías de instalación y documentación de la API.";
  }
  
  // Preguntas sobre salir
  if (pregunta.includes("salir") || pregunta.includes("adiós") || pregunta.includes("chao")) {
    return "¡Gracias por usar el chatbot! Si tienes más preguntas sobre el proyecto 3D2Y Blog, no dudes en consultarme. 👋";
  }
  
  // Preguntas sobre ayuda
  if (pregunta.includes("ayuda") || pregunta.includes("help") || pregunta.includes("qué puedo preguntar")) {
    return "Puedes preguntar sobre: tecnología, funcionalidades, impresión 3D, requerimientos, instalación, Django, base de datos, API, testing o documentación.";
  }
  
  // Respuesta por defecto
  return "Lo siento, no tengo información específica sobre esa pregunta. Puedes preguntar sobre tecnología, funcionalidades, impresión 3D, requerimientos o instalación del proyecto.";
}

// === FUNCIÓN: enviar mensaje del usuario ===
function sendMessage() {
  const text = userInput.value.trim();
  if (!text) return;

  addMessage(text, "user"); // añade mensaje de usuario
  userInput.value = ""; // limpia input

  // pequeña pausa para simular procesamiento
  const respuesta = botResponse(text);
  setTimeout(() => addMessage(respuesta, "bot"), 400);
}

// === EVENTOS ===

// Abrir / cerrar chatbot al hacer clic en la burbuja
if (chatToggle) {
  chatToggle.addEventListener("click", () => {
    chatContainer.classList.add("active");
    userInput.focus();
  });
}

// Cerrar chatbot y limpiar historial de mensajes
if (closeChat) {
  closeChat.addEventListener("click", () => {
    chatContainer.classList.remove("active");
    messages.innerHTML = ""; // limpia mensajes automáticamente
  });
}

// Botón enviar
if (sendBtn) {
  sendBtn.addEventListener("click", sendMessage);
}

// Enviar con tecla Enter
if (userInput) {
  userInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
  });
}

// === INICIALIZACIÓN ===
(function init() {
  // Mensaje inicial del bot para orientar al usuario
  if (messages) {
    addMessage('¡Hola! Soy el asistente del proyecto 3D2Y Blog. Puedes preguntar sobre tecnología, funcionalidades, impresión 3D, requerimientos o instalación.', 'bot');
  }
})();
