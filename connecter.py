with open("static/prototype-GeologieBF.html", "r", encoding="utf-8") as f:
    html = f.read()

script_connexion = """
<!-- Bouton flottant Export Excel & Connexion Python GéologieBF -->
<a href="/api/export/excel" style="position:fixed;bottom:85px;right:16px;z-index:9999;background:#10b981;color:white;padding:10px 16px;border-radius:999px;text-decoration:none;font-weight:bold;box-shadow:0 4px 12px rgba(0,0,0,0.3);">
  📥 Export Excel (.xlsx)
</a>
<script>
async function sauvegarderStationPython(data) {
  const res = await fetch('/api/stations', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });
  return await res.json();
}

// Écoute automatique des boutons d'enregistrement sur la page
document.addEventListener('click', async function(e) {
  const btn = e.target.closest('button');
  if (!btn) return;
  const texte = btn.innerText.toLowerCase();
  
  if (texte.includes('enregistrer')) {e.preventDefault();
    const section = btn.closest('form, section, div') || document;
    const inputs = Array.from(section.querySelectorAll('input:not([type="file"]), select, textarea'));
    
    // Extraction des coordonnées GPS si saisies sous forme "lat, lon"
    let lat = 12.3714, lon = -1.5197; // Ouagadougou par défaut si vide
    const gpsInput = inputs.find(el => (el.previousElementSibling?.innerText || el.placeholder || '').toLowerCase().includes('gps'));
    if (gpsInput && gpsInput.value.includes(',')) {
      const parts = gpsInput.value.split(',');
      lat = parseFloat(parts[0].trim()) || lat;
      lon = parseFloat(parts[1].trim()) || lon;
    }

    const valeurs = inputs.map(el => el.value.trim()).filter(v => v !== '');
    const payload = {
      code_station: valeurs[0] || "ST-" + Date.now().toString().slice(-4),
      latitude: lat,
      longitude: lon,
      lithologie: valeurs[2] || "Non précisée",
      alteration: "",
      direction_deg: 0,
      pendage_deg: 0,
      sens_pendage: "",
      observations: valeurs.join(" | ")
    };

    try {
      const rep = await sauvegarderStationPython(payload);
      console.log("Réponse Python :", rep);
    } catch (err) {
      console.error("Erreur envoi Python :", err);
    }
  }
});
</script>
"""
pwa_code = """
<link rel="manifest" href="/static/manifest.json">
<meta name="theme-color" content="#065f46">
<script>
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("/static/sw.js");
  }
</script>
"""
html = html.replace("</head>", pwa_code + "\n</head>")
html = html + "\n" + script_connexion
ecran_connexion = """
<div id="modal-connexion" style="position:fixed;inset:0;background:rgba(6,78,59,0.96);z-index:99999;display:flex;align-items:center;justify-content:center;padding:16px;">
  <div style="background:white;color:#111827;padding:24px;border-radius:16px;max-width:400px;width:100%;box-shadow:0 10px 25px rgba(0,0,0,0.4);">
    <h2 style="margin-top:0;color:#065f46;">Bienvenue sur GéologieBF</h2>
    <p style="font-size:14px;color:#4b5563;">Veuillez renseigner vos informations pour continuer :</p>
    <form id="form-connexion" style="display:flex;flex-direction:column;gap:12px;">
      <input type="text" id="user-nom" placeholder="Nom de famille" required style="padding:10px;border:1px solid #d1d5db;border-radius:8px;">
      <input type="text" id="user-prenom" placeholder="Prénom" required style="padding:10px;border:1px solid #d1d5db;border-radius:8px;">
      <input type="text" id="user-profil" placeholder="Université, centre de formation ou activité" required style="padding:10px;border:1px solid #d1d5db;border-radius:8px;">
      <button type="submit" style="background:#065f46;color:white;border:none;padding:12px;border-radius:8px;font-weight:bold;cursor:pointer;">Entrer</button>
    </form>
  </div>
</div>
<script>
  document.addEventListener("DOMContentLoaded", () => {
    const modal = document.getElementById("modal-connexion");
    if (sessionStorage.getItem("geologiebf_ok")) modal.style.display = "none";
    document.getElementById("form-connexion").addEventListener("submit", async (e) => {
      e.preventDefault();
      const nom = document.getElementById("user-nom").value;
      const prenom = document.getElementById("user-prenom").value;
      const profil = document.getElementById("user-profil").value;
      try {
        await fetch("/api/connexion", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ nom, prenom, profil })
        });
      } catch (err) {}
      sessionStorage.setItem("geologiebf_ok", "1");
      modal.style.display = "none";
    });
  });
</script>
"""
html = html.replace("</body>", ecran_connexion + "\n</body>")
html = html + "\n" + script_connexion
with open("static/index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("SUCCES : Formulaire connecte a Python !")