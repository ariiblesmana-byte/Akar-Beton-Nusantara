# ============================================================
# AKAR & BETON: NUSANTARA - Skenario Rescue Gedung Berakar (Lantai 3)
# Letakkan file ini di: game/skenario_rescue_lantai3.rpy
# ============================================================

default rescue_lantai3_selesai = False
default waktu_tourniquet_detik = 0
default kru_triage_fase = 0
default pack_anjing_teralihkan = False

label skenario_rescue_lantai3:
    scene bg black
    "Skenario Rescue: Gedung Berakar — Lantai 3 (Sektor B)"
    "Lantai runtuh memicu patah tulang, laserasi paha, dan gegar otak pada seorang rekan."
    "Anjing liar berkeliaran di tangga, dan harimau terdeteksi di koridor paralel."

    $ trauma_state.arterial_bleed = True
    $ trauma_state.fracture = True
    $ trauma_state.concussion = True
    $ player_state.weather = "fog"
    $ player_state.surface = "wet_moss"
    $ kru_triage_fase = 1

    # Fase 1: Amankan perimeter & hentikan darah (0-30 detik)
    menu:
        "Fase 1 (0-30 dtk) — Pendarahan deras di paha. Apa tindakan kru?"
        "Pasang tourniquet segera (Nakes) & catat waktu":
            $ trauma_state.apply_tourniquet(0)
            $ kru_triage_fase = 2
            "Tourniquet terpasang. Bau darah berhenti menyebar."
        "Langsung seret rekan ke tangga (berisiko bau darah)":
            $ player_state.is_carrying_body = True
            $ player_state.step_traversal(distance_m=20.0, wants_jog=False)
            "Bau darah memicu scent cone ke arah koridor paralel!"

    # Pengalihan pack anjing liar
    menu:
        "Pack anjing liar mendekat di tangga. Gunakan pengusir?"
        "Lempar flare / strobe (mematahkan line of sight)":
            $ use_deterrent("flare")
            $ pack_anjing_teralihkan = True
        "Gunakan asap basah / damar (awas ventilasi sempit)":
            $ use_deterrent("smoke")
            $ pack_anjing_teralihkan = True
        "Lempar decoy suara ke arah berlawanan":
            $ use_deterrent("decoy")
            $ pack_anjing_teralihkan = True

    # Fase 2: Stabilisasi & pilih mode evakuasi (30-90 detik)
    $ kru_triage_fase = 2
    menu:
        "Fase 2 (30-90 dtk) — Pilih metode evakuasi turun ke buritan RV:"
        "Drag (celah sempit, darah memanjang)":
            $ player_state.is_carrying_body = True
            $ res = player_state.step_traversal(distance_m=40.0)
            "Evakuasi mode Drag selesai. Noise: [res['noise']], Stamina: [res['stamina']]."
        "Tandu / Improvised Litter (2 pemain, stabil untuk patah tulang)":
            $ player_state.is_carrying_body = True
            $ res = player_state.step_traversal(distance_m=40.0)
            "Evakuasi dengan tandu selesai dengan aman. Patah tulang tetap stabil."

    # Fase 3: Handover di RV
    $ kru_triage_fase = 3
    $ player_state.is_carrying_body = False
    $ rescue_lantai3_selesai = True
    "Fase 3 — Handover di buritan RV selesai. Waktu tourniquet dicatat di papan log medis."
    return
