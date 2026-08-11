from .database import engine, SessionLocal, Base
from .models import MenuItem, Reservation

def init_and_seed_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Check if items already exist
    if db.query(MenuItem).count() > 0:
        db.close()
        return

    items = [
        # TADIM MENÜSÜ
        MenuItem(
            category="degustazione",
            name_it="Menu Degustazione dello Chef (5 Portate)",
            name_tr="Şefin 5 Aşamalı Tadım Menüsü",
            name_en="Chef's 5-Course Tasting Menu",
            desc_tr="1. Burrata di Puglia & Balzamik Havyarı | 2. Trüflü Dana Carpaccio | 3. Taze El Açması Tagliolini al Tartufo | 4. Dana Bonfile al Chianti | 5. İmza Tiramisù",
            desc_en="1. Pugliese Burrata & Balsamic Pearls | 2. Black Truffle Beef Carpaccio | 3. Fresh Handmade Truffle Tagliolini | 4. Beef Fillet in Chianti Glaze | 5. Signature Tiramisù",
            desc_it="Percorso degustazione di 5 portate curato dallo Chef.",
            price="3.250 ₺",
            tags="Tadım Menüsü, Şefin İmzası",
            wine_pairing="Sommelier Şarap Eşleşmesi (+ 1.850 ₺)"
        ),

        # ANTIPASTI
        MenuItem(
            category="antipasti",
            name_it="Pane & Burro al Tartufo",
            name_tr="Trüflü Tereyağı & Focaccia",
            name_en="Warm Rosemary Focaccia & Truffle Butter",
            desc_tr="Taze fırınlanmış biberiyeli focaccia, trüf tereyağı, zeytin ezmesi",
            desc_en="Freshly baked rosemary focaccia, artisan truffle butter, olive tapenade",
            price="250 ₺",
            tags="Başlangıç"
        ),
        MenuItem(
            category="antipasti",
            name_it="Burrata di Puglia con Pomodori Antichi",
            name_tr="Puglia Burratası & Yadigâr Domatesler",
            name_en="Pugliese Burrata & Heirloom Tomatoes",
            desc_tr="Taze Puglia burratası, fırınlanmış renkli yadigâr domatesler, fesleğen yağı, 12 yıllık Modena balzamik havyarı",
            desc_en="Artisanal burrata from Puglia, roasted heirloom tomatoes, cold-pressed basil infusion, 12-year aged Modena balsamic pearls",
            price="690 ₺",
            tags="Vejetaryen, Şefin İmzası, Glutensiz",
            wine_pairing="Pinot Grigio delle Venezie DOC"
        ),
        MenuItem(
            category="antipasti",
            name_it="Carpaccio di Manzo al Tartufo Pregiato",
            name_tr="Trüflü Dana Carpaccio",
            name_en="Black Truffle Beef Carpaccio",
            desc_tr="İnce dilimlenmiş dinlendirilmiş dana antrikot, trüf mayonezi, 24 ay Parmigiano-Reggiano, kapari çıtırı",
            desc_en="Prime dry-aged beef tenderloin, winter black truffle cream, 24-month Parmigiano-Reggiano crisps, caper petals",
            price="780 ₺",
            tags="Şefin İmzası",
            wine_pairing="Chianti Classico Riserva DOCG"
        ),
        MenuItem(
            category="antipasti",
            name_it="Tartare di Tonno Rosso e Agrumi",
            name_tr="Kızıl Ton Balığı Tartar",
            name_en="Bluefin Tuna Tartare",
            desc_tr="Ege taze ton balığı, Sicilya kan portakalı jeli, avokado kreması, çıtır pirinç tuiles",
            desc_en="Wild bluefin tuna tartare, Sicilian blood orange reduction, avocado mousse, crisp rice paper",
            price="840 ₺",
            tags="Deniz Mahsulü, Glutensiz",
            wine_pairing="Vermentino di Sardegna DOC"
        ),

        # PRIMI PIATTI
        MenuItem(
            category="primi",
            name_it="Tagliolini al Tartufo Pregiato",
            name_tr="Taze Siyah Trüflü Tagliolini",
            name_en="Fresh Handcrafted Truffle Tagliolini",
            desc_tr="Her sabah taze açılan 30 sarılı el yapımı tagliolini, trüf tereyağı emülsiyonu, taze siyah trüf dilimleri",
            desc_en="Daily hand-rolled 30-yolk tagliolini, Normandy truffle butter emulsion, freshly shaved black truffles",
            price="920 ₺",
            tags="El Açması, Şefin İmzası, Vejetaryen",
            wine_pairing="Barolo DOCG di Serralunga"
        ),
        MenuItem(
            category="primi",
            name_it="Pappardelle al Ragù d'Anatra",
            name_tr="Ördek Ragùlu Geniş Pappardelle",
            name_en="Braised Duck Pappardelle with Juniper",
            desc_tr="Geniş taze pappardelle, 8 saat ağır ateşte pişmiş ördek ragùsu, ardıç tohumu, Pecorino Toscano",
            desc_en="Broad ribbons of pasta, slow-braised duck leg ragù, Tuscan juniper berry essence, aged Pecorino",
            price="860 ₺",
            tags="El Açması",
            wine_pairing="Brunello di Montalcino DOCG"
        ),
        MenuItem(
            category="primi",
            name_it="Risotto all'Astice e Zafferano",
            name_tr="Istakozlu & Safranlı Risotto",
            name_en="Lobster & Saffron Carnaroli Risotto",
            desc_tr="Istakoz bulyonunda pişmiş Carnaroli pirinci, ılık tereyağlı ıstakoz kuyruğu, Aquila safranı, Amalfi limon kabuğu",
            desc_en="Carnaroli rice in lobster bisque, buttered lobster tail, Aquila saffron, preserved lemon zest",
            price="1.250 ₺",
            tags="Deniz Mahsulü, Şefin İmzası",
            wine_pairing="Franciacorta Brut DOCG"
        ),

        # SECONDI PIATTI
        MenuItem(
            category="secondi",
            name_it="Filetto di Manzo al Chianti Classico",
            name_tr="Chianti Soslu Dana Bonfile",
            name_en="Beef Tenderloin with Chianti Glaze",
            desc_tr="Kömür ateşinde mühürlenmiş dana bonfile, Chianti şarap redüksiyonu, ipeksi kereviz püresi, yabani kuşkonmaz",
            desc_en="Charcoal-seared beef tenderloin, Chianti Classico reduction, silky celeriac purée, wild asparagus",
            price="1.350 ₺",
            tags="Şefin İmzası, Glutensiz",
            wine_pairing="Amarone della Valpolicella DOCG"
        ),
        MenuItem(
            category="secondi",
            name_it="Branzino in Guazzetto di Zafferano",
            name_tr="Safran Soslu Çıtır Levrek",
            name_en="Pan-Seared Sea Bass with Saffron Emulsion",
            desc_tr="Derisi çıtır tavada levrek fileto, safranlı deniz suyu emülsiyonu, karamelize rezene kökü, bebek havuçlar",
            desc_en="Crisp-skin sea bass fillet, golden saffron broth, braised baby fennel, glazed carrots",
            price="1.100 ₺",
            tags="Deniz Mahsulü, Glutensiz",
            wine_pairing="Gavi di Gavi DOCG"
        ),

        # DOLCI
        MenuItem(
            category="dolci",
            name_it="Tiramisù Tradizionale 'La Gabbia'",
            name_tr="İmza Tiramisu La Gabbia",
            name_en="Signature Deconstructed Tiramisu",
            desc_tr="Geleneksel ev yapımı Savoyardi bisküvisi, özel kavrum espresso, hafif mascarpone kreması, Valrhona kakao",
            desc_en="House-made savoiardi, specialty roasted espresso soak, airy mascarpone cloud, Valrhona cocoa",
            price="420 ₺",
            tags="İmza Tatlı, Vejetaryen",
            wine_pairing="Passito di Pantelleria DOC"
        ),

        # BEVANDE
        MenuItem(
            category="bevande",
            name_it="Negroni Riserva 'La Gabbia'",
            name_tr="Meşe Fıçıda Dinlendirilmiş Negroni",
            name_en="Oak-Aged Signature Negroni",
            desc_tr="Gin, Carpano Antica Formula, Campari, kiraz meşesi dumanı, portakal esansı",
            desc_en="Gin, Carpano Antica Formula, Campari, oak smoke, orange oils",
            price="580 ₺",
            tags="İmza Kokteyl"
        ),
        MenuItem(
            category="bevande",
            name_it="Barolo DOCG - Pio Cesare (Piemonte)",
            name_tr="Barolo Kırmızı Şarap",
            name_en="Barolo DOCG (Red Wine)",
            desc_tr="Nebbiolo üzümü, 36 ay meşe fıçı. Şişe: 3.900 ₺ | Kadeh: 780 ₺",
            desc_en="100% Nebbiolo, 36 months in oak. Bottle: 3.900 ₺ | Glass: 780 ₺",
            price="Şişe: 3.900 ₺ / Kadeh: 780 ₺",
            tags="Özel Şarap Kavı"
        )
    ]

    for item in items:
        db.add(item)

    db.commit()
    db.close()
