import time
import random
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.common.action_chains import ActionChains

# Categorías y palabras para generar búsquedas aleatorias
TOPICS = [
    "noticias", "últimas noticias", "novedades", "actualidad", "breaking news",
    "tecnología", "inteligencia artificial", "gadgets", "smartphones", "tablets",
    "recetas", "cocina", "comida", "gastronomía", "postres",
    "clima", "tiempo", "pronóstico", "temperatura", "meteorología",
    "películas", "series", "cine", "streaming", "Netflix", "documentales",
    "tutoriales", "guía", "cómo hacer", "aprender", "curso",
    "viajes", "turismo", "destinos", "vacaciones", "hoteles", "vuelos",
    "deportes", "fútbol", "resultados", "partidos", "NBA", "tenis",
    "música", "canciones", "artistas", "conciertos", "álbumes", "Spotify",
    "libros", "lectura", "novelas", "bestsellers", "audiolibros", "poesía",
    "salud", "bienestar", "ejercicio", "fitness", "yoga", "nutrición",
    "historia", "cultura", "arte", "museos", "exposiciones", "arqueología",
    "ciencia", "investigación", "descubrimientos", "espacio", "astronomía", "física",
    "fotografía", "cámaras", "edición", "fotos", "Photoshop", "retratos",
    "jardinería", "plantas", "flores", "huerto", "bonsái", "suculentas",
    "automóviles", "coches", "motos", "vehículos", "Tesla", "eléctricos",
    "moda", "tendencias", "ropa", "estilo", "zapatos", "accesorios",
    "videojuegos", "gaming", "consolas", "PC", "PlayStation", "Xbox",
    "economía", "finanzas", "inversiones", "bolsa", "criptomonedas", "Bitcoin",
    "educación", "cursos", "universidad", "estudiar", "idiomas", "inglés",
    "mascotas", "perros", "gatos", "animales", "veterinario", "adopción",
    "arquitectura", "diseño", "decoración", "interiores", "casas", "muebles",
    "programación", "Python", "JavaScript", "desarrollo web", "apps", "código",
    "negocios", "emprendimiento", "startups", "marketing", "ventas", "empresas",
    "psicología", "terapia", "meditación", "mindfulness", "autoayuda", "motivación",
    "medio ambiente", "ecología", "sostenibilidad", "reciclaje", "cambio climático",
    "belleza", "maquillaje", "skincare", "cosmética", "peinados", "uñas",
    "restaurantes", "cafeterías", "comida rápida", "delivery", "menú", "chef",
    "tecnología móvil", "iPhone", "Android", "aplicaciones", "WhatsApp", "redes sociales",
    "trabajo", "empleo", "CV", "entrevista", "remoto", "freelance",
    "hogar", "limpieza", "organización", "bricolaje", "reparaciones", "electrodomésticos",
    "bebidas", "café", "té", "vino", "cócteles", "cerveza",
    "eventos", "fiestas", "bodas", "cumpleaños", "celebraciones", "regalos",
    "ciclismo", "bicicletas", "running", "natación", "gimnasio", "crossfit",
    "anime", "manga", "comics", "superhéroes", "Marvel", "DC",
    "astronomía", "planetas", "estrellas", "telescopio", "NASA", "universo",
    "idiomas", "traducción", "gramática", "vocabulario", "pronunciación", "francés",
    "religión", "espiritualidad", "filosofía", "budismo", "cristianismo", "islam",
    "política", "elecciones", "gobierno", "democracia", "leyes", "derechos"
]

MODIFIERS = [
    "mejores", "top", "nuevos", "últimos", "populares", "trending",
    "recomendados", "gratis", "online", "2025", "hoy", "ahora",
    "baratos", "premium", "profesional", "fácil", "rápido", "simple",
    "completo", "avanzado", "básico", "intermedio", "experto", "principiantes",
    "económico", "lujo", "calidad", "ofertas", "descuentos", "promociones",
    "cerca", "local", "internacional", "mundial", "nacional", "regional",
    "moderno", "clásico", "vintage", "retro", "contemporáneo", "tradicional",
    "innovador", "revolucionario", "único", "exclusivo", "limitado", "especial"
]

def generate_random_search():
    """Genera una búsqueda aleatoria combinando palabras"""
    search_type = random.choice(['simple', 'combined', 'with_modifier', 'question'])
    
    if search_type == 'simple':
        # Búsqueda simple de 1-2 palabras
        if random.random() < 0.5:
            return random.choice(TOPICS)
        else:
            return f"{random.choice(TOPICS)} {random.choice(TOPICS)}"
    
    elif search_type == 'combined':
        # Combinar dos temas relacionados
        topic1 = random.choice(TOPICS)
        topic2 = random.choice(TOPICS)
        return f"{topic1} {topic2}"
    
    elif search_type == 'with_modifier':
        # Tema con modificador
        modifier = random.choice(MODIFIERS)
        topic = random.choice(TOPICS)
        if random.random() < 0.5:
            return f"{modifier} {topic}"
        else:
            return f"{topic} {modifier}"
    
    else:  # question
        # Preguntas comunes
        questions = [
            f"qué es {random.choice(TOPICS)}",
            f"cómo {random.choice(TOPICS)}",
            f"dónde {random.choice(TOPICS)}",
            f"cuándo {random.choice(TOPICS)}",
            f"por qué {random.choice(TOPICS)}",
            f"{random.choice(TOPICS)} cerca de mi"
        ]
        return random.choice(questions)

def setup_driver(browser="edge", use_profile=False):
    """Configura el driver del navegador con anti-detección mejorada"""
    
    if browser.lower() == "edge":
        # Edge es el mejor para Bing (es de Microsoft)
        edge_options = EdgeOptions()
        
        # NO usar perfil para evitar conflictos (Edge debe estar cerrado)
        # El script te pedirá que inicies sesión manualmente la primera vez
        
        # Anti-detección
        edge_options.add_argument("--disable-blink-features=AutomationControlled")
        edge_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        edge_options.add_experimental_option('useAutomationExtension', False)
        edge_options.add_argument("--start-maximized")
        edge_options.add_argument("--disable-dev-shm-usage")
        edge_options.add_argument("--no-sandbox")
        
        print("📁 Abriendo Edge en modo automatizado...")
        print("⚠️  Si no estás logueado, inicia sesión en Bing manualmente cuando se abra.")
        
        driver = webdriver.Edge(options=edge_options)
        
    elif browser.lower() == "brave":
        # Brave usa el mismo driver que Chrome
        chrome_options = Options()
        
        # Ruta de Brave
        brave_path = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
        if os.path.exists(brave_path):
            chrome_options.binary_location = brave_path
        else:
            # Ruta alternativa
            brave_path = r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe"
            if os.path.exists(brave_path):
                chrome_options.binary_location = brave_path
        
        # Anti-detección
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--no-sandbox")
        
        print("📁 Abriendo Brave en modo automatizado...")
        print("⚠️  Si no estás logueado, inicia sesión en Bing manualmente cuando se abra.")
        
        driver = webdriver.Chrome(options=chrome_options)
        
    else:  # Chrome
        chrome_options = Options()
        
        # Anti-detección
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--no-sandbox")
        
        print("📁 Abriendo Chrome en modo automatizado...")
        print("⚠️  Si no estás logueado, inicia sesión en Bing manualmente cuando se abra.")
        
        driver = webdriver.Chrome(options=chrome_options)
    
    # Ocultar propiedades de webdriver
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    return driver

def random_mouse_movement(driver):
    """Simula movimientos aleatorios del mouse"""
    try:
        actions = ActionChains(driver)
        for _ in range(random.randint(2, 5)):
            x_offset = random.randint(-100, 100)
            y_offset = random.randint(-100, 100)
            actions.move_by_offset(x_offset, y_offset)
            actions.perform()
            time.sleep(random.uniform(0.1, 0.3))
    except:
        pass

def perform_search(driver, search_term, is_first_search=False):
    """Realiza una búsqueda en Bing con comportamiento más humano y variable"""
    try:
        # Solo ir a bing.com en la primera búsqueda
        if is_first_search:
            driver.get("https://www.bing.com")
            time.sleep(random.uniform(2, 4))
        else:
            # En búsquedas siguientes, buscar desde donde estamos
            time.sleep(random.uniform(1, 3))
        
        # A veces mover el mouse, a veces no
        if random.random() < 0.6:  # 60% de probabilidad
            random_mouse_movement(driver)
        
        # Buscar el campo de búsqueda
        try:
            search_box = driver.find_element(By.NAME, "q")
        except:
            # Si no encuentra el campo, ir a bing.com
            driver.get("https://www.bing.com")
            time.sleep(random.uniform(2, 4))
            search_box = driver.find_element(By.NAME, "q")
        
        # Limpiar el campo de búsqueda
        search_box.clear()
        time.sleep(random.uniform(0.3, 0.8))
        
        # Click en el campo de búsqueda (a veces)
        if random.random() < 0.7:  # 70% de probabilidad
            search_box.click()
            time.sleep(random.uniform(0.3, 1.0))
        
        # Simula escritura humana con variación
        for char in search_term:
            search_box.send_keys(char)
            # Pausas más realistas, a veces más largas
            if random.random() < 0.15:  # 15% de probabilidad de pausa larga
                time.sleep(random.uniform(0.4, 1.2))
            else:
                time.sleep(random.uniform(0.05, 0.3))
        
        time.sleep(random.uniform(0.3, 1.2))
        search_box.send_keys(Keys.RETURN)
        
        # Espera variable
        time.sleep(random.uniform(2, 5))
        
        # Comportamiento de scroll variable
        scroll_behavior = random.choice(['none', 'single', 'multiple', 'smooth'])
        
        if scroll_behavior == 'single':
            # Un solo scroll
            scroll_amount = random.randint(200, 900)
            driver.execute_script(f"window.scrollTo(0, {scroll_amount});")
            time.sleep(random.uniform(2, 5))
            
        elif scroll_behavior == 'multiple':
            # Varios scrolls pequeños (como leer)
            num_scrolls = random.randint(2, 4)
            for _ in range(num_scrolls):
                scroll_amount = random.randint(150, 400)
                driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
                time.sleep(random.uniform(1, 3))
                
        elif scroll_behavior == 'smooth':
            # Scroll suave hacia abajo y luego un poco arriba
            driver.execute_script(f"window.scrollTo(0, {random.randint(400, 700)});")
            time.sleep(random.uniform(2, 4))
            driver.execute_script(f"window.scrollBy(0, -{random.randint(50, 150)});")
            time.sleep(random.uniform(1, 2))
        
        # Si no hizo scroll, solo espera
        else:
            time.sleep(random.uniform(2, 4))
        
        # A veces hacer click en un resultado (probabilidad variable)
        click_probability = random.uniform(0.2, 0.5)  # Entre 20% y 50%
        if random.random() < click_probability:
            try:
                results = driver.find_elements(By.CSS_SELECTOR, "h2 a")
                if results:
                    # A veces click en los primeros, a veces más abajo
                    max_index = min(random.randint(3, 6), len(results))
                    random.choice(results[:max_index]).click()
                    time.sleep(random.uniform(3, 8))
                    driver.back()
                    time.sleep(random.uniform(2, 5))
            except:
                pass
        
        print(f"✓ Búsqueda completada: {search_term}")
        return True
    except Exception as e:
        print(f"✗ Error en búsqueda '{search_term}': {e}")
        return False

def main():
    """Función principal"""
    print("=== Automatización de Búsquedas en Bing ===\n")
    print("⚠️  ADVERTENCIA: Microsoft puede detectar automatización.")
    print("    Usa con moderación y bajo tu propia responsabilidad.\n")
    
    # Navegador fijo: Edge
    browser = "edge"
    print(f"🌐 Navegador: Microsoft Edge (optimizado para Bing)")
    print(f"ℹ️  Si no estás logueado en Bing, tendrás 30 segundos para iniciar sesión.\n")
    
    # Configuración fija: 100 búsquedas
    num_searches = 100
    print(f"📊 Configurado para realizar {num_searches} búsquedas automáticas")
    print(f"⏱️  Tiempo estimado: {num_searches * 0.58 / 60:.1f} horas (aprox.)\n")
    
    print(f"\n🚀 Iniciando {browser.upper()}...")
    driver = setup_driver(browser=browser, use_profile=False)
    
    # Ir directamente a Bing
    print("\n🌐 Navegando a Bing...")
    driver.get("https://www.bing.com")
    
    # Dar tiempo para iniciar sesión manualmente si es necesario
    print("\n⏳ Tienes 30 segundos para iniciar sesión en Bing si es necesario...")
    print("   (Si ya estás logueado, solo espera)")
    print("   Presiona Ctrl+C para cancelar\n")
    time.sleep(30)
    
    print("✅ Comenzando búsquedas automáticas...\n")
    
    try:
        searches_done = 0
        # Generar búsquedas aleatorias únicas
        search_terms = []
        for _ in range(num_searches):
            search_terms.append(generate_random_search())
        
        for i, term in enumerate(search_terms, 1):
            print(f"\n[{i}/{num_searches}] Buscando: {term}")
            is_first = (i == 1)
            if perform_search(driver, term, is_first_search=is_first):
                searches_done += 1
            
            # Pausa variable entre búsquedas (15 a 55 segundos)
            if i < num_searches:
                wait_time = random.uniform(15, 55)  # Entre 15 seg y 55 seg
                print(f"⏳ Esperando {wait_time:.1f} segundos...")
                time.sleep(wait_time)
        
        print(f"\n=== Completado: {searches_done}/{num_searches} búsquedas exitosas ===")
        
    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario")
    except Exception as e:
        print(f"\nError general: {e}")
    finally:
        time.sleep(2)
        driver.quit()
        print("Navegador cerrado")

if __name__ == "__main__":
    main()
