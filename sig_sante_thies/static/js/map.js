////////////////////////////////////////////////////
// Couleurs par catégorie d'établissement
const couleurs = {
    "Hôpital public": "#e92525",
    "Hôpital privé": "#e92525",
    "Centre de santé": "#247bcc",
    "Poste de santé": "#1cdd46",
    "Centre médico social": "#9E9E9E",
    "Centre medico social": "#9E9E9E"
};

const getColorByType = (type) => couleurs[type] || "#2b4d63";

// Style des établissements (points)
const styleEtablissement = (feature) => {
    return {
        radius: 6,
        fillColor: getColorByType(feature.properties.categorie_nom),
        weight: 1,
        opacity: 1,
        color: "black",
        fillOpacity: 0.9
    };
};

// Style des communes (polygones)
const styleCommune = {
    color: "#123B52",
    weight: 1.5,
    fillColor: "#087F8C",
    fillOpacity: 0.08
};

////////////////////////////////////////////////////
// Légende
const legend = L.control({ position: "bottomright" });

legend.onAdd = function (map) {
    const div = L.DomUtil.create("div", "info legend");
    const legendeCategories = {
        "Hôpital": "#e92525",
        "Centre de santé": "#247bcc",
        "Poste de santé": "#1cdd46",
        "Centre médico social": "#9E9E9E"
    };

    div.innerHTML = "<h4>Établissements sanitaires</h4>";

    for (const categorie in legendeCategories) {
        div.innerHTML += `
            <div>
                <span class="legend-point" style="background:${legendeCategories[categorie]};"></span>
                ${categorie}
            </div>
        `;
    }

    div.innerHTML += `
        <div>
            <span class="legend-commune"></span>
            Limite de commune
        </div>
    `;

    return div;
};

////////////////////////////////////////////////////
// Initialisation de la carte
window.addEventListener("map:init", function (e) {
    const map = e.detail.map;
    const lc = map.layerscontrol;

    fetch(GEOJSON_URL)
        .then(response => {
            if (!response.ok) throw new Error("Erreur HTTP");
            return response.json();
        })
        .then(data => {
            // Couche des communes
            const communes = L.geoJSON(data, {
                filter: (feature) => feature.properties.type === "commune",
                style: styleCommune,
                onEachFeature: function (feature, layer) {
                    layer.bindTooltip(feature.properties.nom, { sticky: true });
                    layer.on("mouseover", () => layer.setStyle({ weight: 3, fillOpacity: 0.25 }));
                    layer.on("mouseout", () => communes.resetStyle(layer));
                }
            });

            // Couche des établissements
            const etablissements = L.geoJSON(data, {
                filter: (feature) => feature.properties.type === "etablissement",
                pointToLayer(feature, latlng) {
                    return L.circleMarker(latlng, styleEtablissement(feature));
                },
                onEachFeature: function (feature, layer) {
                    const p = feature.properties;
                    layer.bindPopup(`
                        <b>${p.nom}</b><br>
                        ${p.categorie_nom}<br>
                        ${p.commune_nom ? "Commune : " + p.commune_nom + "<br>" : ""}
                        <a href="${p.url}">Voir le détail</a>
                    `);
                }
            });

            // Les communes en dessous, les établissements au-dessus
            communes.addTo(map);
            etablissements.addTo(map);

            if (lc) {
                lc.addOverlay(communes, "Communes");
                lc.addOverlay(etablissements, "Établissements");
            }

            if (communes.getLayers().length) {
                map.fitBounds(communes.getBounds());
            } else if (etablissements.getLayers().length) {
                map.fitBounds(etablissements.getBounds());
            }

            legend.addTo(map);
        })
        .catch(error => console.error("Impossible de charger les données :", error));
});
