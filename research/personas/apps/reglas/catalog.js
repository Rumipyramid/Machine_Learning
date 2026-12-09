window.__LAPUERTA_CATALOG__ = {
  "meta": {
    "version": "1.6",
    "fecha": "2026-12-09",
    "descripcion": "Catalogo declarativo de 26 preguntas para lapuerta (compartido por simulate_rules.py y apps/reglas). Cada pregunta declara su tema, origen (variable_calibrada o regla_heuristica) y regla de evaluacion."
  },
  "temas": [
    {"id": "mercado",      "label": "Mercado y confianza"},
    {"id": "salud",        "label": "Salud y triaje"},
    {"id": "vida",         "label": "Vida y familia"},
    {"id": "desastres",    "label": "Desastres y El Niño"},
    {"id": "canales_ia",   "label": "Canales, opt-in e IA"},
    {"id": "microseguros", "label": "Microseguros y plataformas"}
  ],
  "preguntas": [
    {
      "id": "confianza",
      "tema": "mercado",
      "label": "¿Confías en las aseguradoras?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "confianza_aseguradora",
      "favorable": "confia_plena",
      "cats": [
        {"key": "confia_plena", "label": "Confío", "tone": "hi"},
        {"key": "neutral",      "label": "Neutral", "tone": "lo"},
        {"key": "desconfia",    "label": "Desconfío", "tone": "alert"}
      ],
      "lens": "La confianza sube con corredor y buena experiencia previa, pero cae fuerte ante un mal siniestro propio o de un familiar (SBS 2023 F-1: 47% cita incumplimiento del servicio).",
      "reco": "Priorizar cumplimiento verificable en siniestros, lenguaje claro en coberturas y soporte del canal corredor en segmentos escépticos."
    },
    {
      "id": "tenencia",
      "tema": "mercado",
      "label": "¿Tienes algún seguro actualmente?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "tenencia_seguro",
      "favorable": "voluntario",
      "cats": [
        {"key": "voluntario",       "label": "Seguro voluntario", "tone": "hi"},
        {"key": "solo_obligatorio", "label": "Solo obligatorio",  "tone": "mid"},
        {"key": "ninguno",          "label": "Ninguno",           "tone": "lo"}
      ],
      "lens": "Cerca de 4 de cada 10 peruanos tiene o tuvo seguro; la tenencia voluntaria se concentra en NSE altos, Lima y personas con empleo formal.",
      "reco": "Diseñar productos de entrada (microseguros) para convertir a quienes hoy solo tienen cobertura obligatoria o ninguna."
    },
    {
      "id": "contratar",
      "tema": "mercado",
      "label": "¿Contratarías un seguro hoy?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "si_campo_igual": {"campo": "tenencia_seguro", "valor": "voluntario", "retorna": "si"},
      "favorable": "si",
      "umbral_hi": 1.5, "umbral_mid": -0.6, "escala": 0.75,
      "cats": [
        {"key": "si",          "label": "Sí",                  "tone": "hi"},
        {"key": "condiciones", "label": "Sí, con condiciones", "tone": "mid"},
        {"key": "no",          "label": "No",                  "tone": "alert"}
      ],
      "pesos": {
        "confianza_aseguradora": {"confia_plena": 2.0, "neutral": 0.0, "desconfia": -1.5},
        "nse": {"A": 1.5, "B": 1.5, "C": 0.3, "D": -0.5, "E": -1.0},
        "sesgo_presente": {"alto": -1.2, "medio": -0.3, "bajo": 0.5},
        "educacion_financiera": {"alta": 0.8, "media": 0.2, "baja": -0.4},
        "composicion_hogar": {"con_hijos": 0.3, "con_adulto_mayor": 0.3, "hijos_y_adulto_mayor": 0.4}
      },
      "lens": "El cortoplacismo y el precio frenan la compra en NSE bajos; tener dependientes, confianza y educación financiera la impulsan.",
      "reco": "Activar a los indecisos con precio claro, pagos flexibles y pruebas verificables de siniestros pagados a tiempo."
    },
    {
      "id": "marca",
      "tema": "mercado",
      "label": "¿Qué piensas de {brand}?",
      "needs_brand": true,
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "positiva",
      "umbral_hi": 1.5, "umbral_mid": -0.6, "escala": 0.8,
      "cats": [
        {"key": "positiva", "label": "Positiva",         "tone": "hi"},
        {"key": "neutral",  "label": "Neutral / evalúa", "tone": "mid"},
        {"key": "critica",  "label": "Crítica",          "tone": "alert"}
      ],
      "pesos": {
        "confianza_aseguradora": {"confia_plena": 2.0, "neutral": 0.0, "desconfia": -2.0},
        "tenencia_seguro": {"voluntario": 1.0, "solo_obligatorio": 0.0, "ninguno": -0.5},
        "canal_preferido": {"broker_corredor": 1.0, "bancaseguros": 0.7, "directo_digital": -0.3, "ninguno": -0.5},
        "experiencia_siniestro": {"positiva": 0.8, "ninguna": 0.0, "negativa_propia_o_cercana": -1.0}
      },
      "lens": "El reconocimiento de marca rara vez se traduce en confianza automática: la experiencia previa en siniestros mueve la percepción.",
      "reco": "Respaldar la marca con garantías de tiempos de pago y atención ágil fuera de Lima."
    },
    {
      "id": "experiencia_siniestro",
      "tema": "mercado",
      "label": "¿Cuál ha sido tu experiencia (o la de tu entorno) con siniestros?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "experiencia_siniestro",
      "favorable": "positiva",
      "cats": [
        {"key": "positiva",                  "label": "Positiva",           "tone": "hi"},
        {"key": "ninguna",                   "label": "Ninguna",            "tone": "lo"},
        {"key": "negativa_propia_o_cercana", "label": "Negativa (propia/cercana)", "tone": "alert"}
      ],
      "lens": "Cerca de un tercio de la población arrastra una mala experiencia propia o cercana con un reclamo, lo que contamina la disposición a contratar.",
      "reco": "Abordar la objeción del 'no pagan' desde el primer contacto con casos reales y pasos claros de reclamo."
    },
    {
      "id": "automedicacion",
      "tema": "salud",
      "label": "Ante un malestar leve, ¿irías directo al médico o primero a farmacia/casa?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "medico",
      "umbral_hi": 1.4, "umbral_mid": -0.2, "escala": 0.75,
      "cats": [
        {"key": "medico",   "label": "Consulta médica",      "tone": "hi"},
        {"key": "farmacia", "label": "Farmacia / botica",    "tone": "mid"},
        {"key": "casa",     "label": "Automedicación / nada","tone": "alert"}
      ],
      "pesos": {
        "tenencia_seguro": {"voluntario": 1.3, "solo_obligatorio": 0.0, "ninguno": -0.5},
        "nse": {"A": 1.2, "B": 0.8, "C": 0.1, "D": -0.4, "E": -0.8},
        "enfermedad_cronica": {"true": 0.5, "false": 0.0},
        "sesgo_presente": {"alto": -0.5, "medio": 0.0, "bajo": 0.3}
      },
      "lens": "La mayoría resuelve en farmacia o en casa por lentitud del sistema y falta de tiempo, no por desconfianza en el médico (ENSUSALUD F-1056).",
      "reco": "Posicionar la orientación en salud contra la cola y la espera, no contra el médico."
    },
    {
      "id": "triaje_ia_farmacia",
      "tema": "salud",
      "label": "¿Usarías un triaje digital con IA conectado a farmacia y teleconsulta?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 1.0, "umbral_mid": -0.5, "escala": 0.75,
      "cats": [
        {"key": "si",        "label": "Sí, lo usaría",       "tone": "hi"},
        {"key": "con_humano","label": "Solo con humano atrás","tone": "mid"},
        {"key": "no",        "label": "No lo usaría",        "tone": "alert"}
      ],
      "pesos": {
        "acceso_digital": {"alta": 0.9, "media": 0.1, "baja": -1.1},
        "apertura_datos_ia": {"alta": 0.8, "media": 0.1, "baja": -0.7},
        "enfermedad_cronica": {"true": 0.4, "false": 0.0},
        "composicion_hogar": {"con_hijos": 0.4, "hijos_y_adulto_mayor": 0.5, "con_adulto_mayor": 0.3},
        "confianza_aseguradora": {"confia_plena": 0.5, "neutral": 0.0, "desconfia": -0.5}
      },
      "lens": "La mayoría prefiere un modelo híbrido con validación humana disponible y capacidad de consultar también por hijos o adultos mayores.",
      "reco": "Diseñar el triaje en tercera persona ('¿para quién es?') y con escalamiento proactivo a teleconsulta incluida."
    },
    {
      "id": "teleconsulta_incluida",
      "tema": "salud",
      "label": "Si un malestar no mejora en 48h, ¿tomarías una teleconsulta si viene incluida?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 0.8, "umbral_mid": -0.6, "escala": 0.75,
      "cats": [
        {"key": "si",       "label": "Sí, teleconsulta", "tone": "hi"},
        {"key": "presencial","label": "Prefiero presencial","tone": "mid"},
        {"key": "espero",   "label": "Espero / farmacia","tone": "alert"}
      ],
      "pesos": {
        "acceso_digital": {"alta": 1.0, "media": 0.2, "baja": -1.0},
        "generacion": {"Gen_Z_18_27": 0.6, "Millennial_28_43": 0.5, "Gen_X_44_59": 0.0, "Boomer_60_mas": -0.6},
        "enfermedad_cronica": {"true": 0.3, "false": 0.0},
        "sesgo_presente": {"alto": -0.5, "medio": 0.0, "bajo": 0.3}
      },
      "lens": "La condicional 'si viene incluida' es decisiva: si aparece como cobro nuevo en el peor momento, el usuario vuelve a la farmacia o espera.",
      "reco": "Incluir la teleconsulta en la cuota base y disparar un recordatorio proactivo a las 48 horas por WhatsApp."
    },
    {
      "id": "enfermedad_cronica",
      "tema": "salud",
      "label": "¿Manejas alguna condición o malestar de salud crónico?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "enfermedad_cronica",
      "favorable": "true",
      "cats": [
        {"key": "true",  "label": "Sí (crónica)", "tone": "alert"},
        {"key": "false", "label": "No",           "tone": "hi"}
      ],
      "lens": "La prevalencia sube fuertemente con la edad hasta ~80% en mayores de 60 años (INEI ENAHO 3T 2024 F-1205) y eleva el gasto de bolsillo.",
      "reco": "Crear coberturas ambulatorias y de medicamentos recurrentes sin preexistencias excluyentes en el primer escalón."
    },
    {
      "id": "seguro_salud_privado",
      "tema": "salud",
      "label": "¿Pagarías un seguro de salud privado complementario al SIS o EsSalud?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 1.4, "umbral_mid": -0.2, "escala": 0.8,
      "cats": [
        {"key": "si",          "label": "Sí, pagaría",          "tone": "hi"},
        {"key": "solo_bajo",   "label": "Solo si es accesible", "tone": "mid"},
        {"key": "no",          "label": "No, me basta público", "tone": "alert"}
      ],
      "pesos": {
        "nse": {"A": 1.8, "B": 1.2, "C": 0.3, "D": -0.5, "E": -1.2},
        "enfermedad_cronica": {"true": 0.6, "false": 0.0},
        "composicion_hogar": {"con_hijos": 0.4, "hijos_y_adulto_mayor": 0.5, "con_adulto_mayor": 0.3},
        "confianza_aseguradora": {"confia_plena": 0.7, "neutral": 0.0, "desconfia": -0.6}
      },
      "lens": "El gasto de bolsillo y los dependientes empujan la intención en NSE B/C, pero la prima mensual tradicional frena la conversión.",
      "reco": "Ofrecer planes modulares ambulatorios (consultas + exámenes + farmacia) con copagos fijos claros en soles."
    },
    {
      "id": "composicion_hogar",
      "tema": "vida",
      "label": "¿Para quién buscas protección en tu hogar?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "composicion_hogar",
      "favorable": "con_hijos",
      "cats": [
        {"key": "con_hijos",           "label": "Con hijos",               "tone": "hi"},
        {"key": "hijos_y_adulto_mayor","label": "Hijos y adulto mayor",    "tone": "hi"},
        {"key": "con_adulto_mayor",    "label": "Con adulto mayor",        "tone": "mid"},
        {"key": "pareja_sin_hijos",    "label": "Pareja sin hijos",        "tone": "lo"},
        {"key": "solo",                "label": "Solo para mí",            "tone": "lo"}
      ],
      "lens": "Cerca del 60% de los adultos peruanos tiene hijos y/o adultos mayores en el hogar; diseñar solo para un titular individual ignora el motivo real de compra.",
      "reco": "Permitir cotizar y usar el servicio para familiares directos desde la primera pantalla."
    },
    {
      "id": "seguro_vida_dependientes",
      "tema": "vida",
      "label": "¿Contratarías un seguro de vida para proteger los ingresos de tu familia?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 1.3, "umbral_mid": -0.3, "escala": 0.8,
      "cats": [
        {"key": "si",          "label": "Sí, lo contrataría",   "tone": "hi"},
        {"key": "mas_adelante","label": "Lo veré más adelante", "tone": "mid"},
        {"key": "no",          "label": "No me interesa",       "tone": "alert"}
      ],
      "pesos": {
        "composicion_hogar": {"hijos_y_adulto_mayor": 1.1, "con_hijos": 0.9, "con_adulto_mayor": 0.5, "pareja_sin_hijos": 0.1, "solo": -0.8},
        "nse": {"A": 1.3, "B": 0.9, "C": 0.2, "D": -0.4, "E": -0.9},
        "sesgo_presente": {"alto": -1.0, "medio": -0.2, "bajo": 0.5},
        "confianza_aseguradora": {"confia_plena": 0.8, "neutral": 0.0, "desconfia": -0.7},
        "educacion_financiera": {"alta": 0.6, "media": 0.1, "baja": -0.4}
      },
      "lens": "Aunque la presencia de hijos dispara la necesidad percibida, el sesgo del presente convierte la intención en 'lo veré después'.",
      "reco": "Usar compromisos simples (débito automático, renovación sin fricción) y explicar cuánto dinero exacto recibe la familia y en cuántos días."
    },
    {
      "id": "vida_digital_vs_asesor",
      "tema": "vida",
      "label": "Para contratar un seguro de vida, ¿prefieres 100% digital o con asesor humano?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "digital",
      "umbral_hi": 1.2, "umbral_mid": -0.4, "escala": 0.8,
      "cats": [
        {"key": "digital", "label": "100% digital",         "tone": "hi"},
        {"key": "hibrido", "label": "Cotizo web + asesor",  "tone": "mid"},
        {"key": "humano",  "label": "Solo con asesor",      "tone": "alert"}
      ],
      "pesos": {
        "generacion": {"Gen_Z_18_27": 0.9, "Millennial_28_43": 0.5, "Gen_X_44_59": -0.3, "Boomer_60_mas": -0.9},
        "acceso_digital": {"alta": 0.8, "media": 0.0, "baja": -1.0},
        "canal_preferido": {"directo_digital": 0.9, "bancaseguros": 0.0, "broker_corredor": -1.1, "ninguno": -0.2},
        "educacion_financiera": {"alta": 0.5, "media": 0.0, "baja": -0.5}
      },
      "lens": "En seguros de vida complejos la mayoría prefiere recorrido híbrido (APESEG F-1115: 76% cotiza digital pero solo ~20% contrata sin humano).",
      "reco": "Ofrecer cotizador transparente online con paso a asesor humano en un clic cuando surgen dudas de exclusiones o beneficiarios."
    },
    {
      "id": "ahorro_prevision_afp",
      "tema": "vida",
      "label": "Ante la brecha de pensión (retiros AFP / informalidad), ¿contratarías un seguro con ahorro?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 1.4, "umbral_mid": -0.2, "escala": 0.8,
      "cats": [
        {"key": "si",        "label": "Sí, me interesa",    "tone": "hi"},
        {"key": "flexible",  "label": "Solo si es flexible","tone": "mid"},
        {"key": "no",        "label": "No, prefiero liquidez","tone": "alert"}
      ],
      "pesos": {
        "nse": {"A": 1.4, "B": 1.0, "C": 0.2, "D": -0.5, "E": -1.0},
        "sesgo_presente": {"alto": -1.2, "medio": -0.2, "bajo": 0.7},
        "cobertura_previsional": {"AFP": 0.5, "ONP": 0.1, "ninguna": -0.3},
        "educacion_financiera": {"alta": 0.8, "media": 0.1, "baja": -0.5}
      },
      "lens": "Quienes más necesitan previsión (sin AFP ni ONP) son también los más frenados por liquidez y sesgo del presente.",
      "reco": "Diseñar ahorro-protección con aportes pequeños flexibles y sin penalidad confiscatoria al inicio."
    },
    {
      "id": "desastres",
      "tema": "desastres",
      "label": "¿Cuentas con seguro contra desastres naturales?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "seguro_desastres_naturales",
      "favorable": "true",
      "cats": [
        {"key": "true",  "label": "Sí tiene", "tone": "hi"},
        {"key": "false", "label": "No tiene", "tone": "alert"}
      ],
      "lens": "Apenas ~3,3% de hogares cuenta con cobertura contra sismos o desastres pese a vivir en zona altamente sísmica (APESEG).",
      "reco": "Empaquetar cobertura paramétrica de emergencia con pago inmediato en lugar de pólizas tradicionales de reconstrucción."
    },
    {
      "id": "exposicion_nino",
      "tema": "desastres",
      "label": "¿Cuál es tu nivel de exposición a inundaciones y Fenómeno El Niño?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "exposicion_inundacion_nino",
      "favorable": "baja",
      "cats": [
        {"key": "alta",  "label": "Exposición alta",  "tone": "alert"},
        {"key": "media", "label": "Exposición media", "tone": "mid"},
        {"key": "baja",  "label": "Exposición baja",  "tone": "hi"}
      ],
      "lens": "El 57,5% de la población vive en zonas de riesgo alto o muy alto de inundación (F-772), concentrado en la Costa norte y la Selva.",
      "reco": "Focalizar campañas preventivas y paramétricas en Resto Costa y Selva antes de la temporada de lluvias."
    },
    {
      "id": "seguro_parametrico_nino",
      "tema": "desastres",
      "label": "¿Pagarías S/ 10/mes por un seguro paramétrico que paga automático si llueve extremo en tu zona?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 0.9, "umbral_mid": -0.5, "escala": 0.75,
      "cats": [
        {"key": "si",       "label": "Sí, lo contrataría",   "tone": "hi"},
        {"key": "duda",     "label": "Dudo que paguen",      "tone": "mid"},
        {"key": "no",       "label": "No lo pagaría",        "tone": "alert"}
      ],
      "pesos": {
        "exposicion_inundacion_nino": {"alta": 1.1, "media": 0.2, "baja": -0.8},
        "confianza_aseguradora": {"confia_plena": 0.9, "neutral": 0.0, "desconfia": -0.9},
        "tenencia_vivienda": {"propietario_formal": 0.6, "propietario_informal": 0.2, "alquila": -0.3, "cedida": -0.4},
        "bancarizado": {"true": 0.4, "false": -0.4},
        "sesgo_presente": {"alto": -0.5, "medio": 0.0, "bajo": 0.3}
      },
      "lens": "El pago por índice resuelve la informalidad de vivienda y el trámite de peritaje, pero choca con la desconfianza institucional si no se demuestra cómo se gatilla.",
      "reco": "Anclar el gatillo a una fuente pública verificable (SENAMHI) y pagar directo a billetera móvil en menos de 72 horas."
    },
    {
      "id": "tenencia_vivienda",
      "tema": "desastres",
      "label": "¿Cuál es la situación formal de tu vivienda?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "tenencia_vivienda",
      "favorable": "propietario_formal",
      "cats": [
        {"key": "propietario_formal",   "label": "Propietario formal",   "tone": "hi"},
        {"key": "alquila",              "label": "Alquila",              "tone": "mid"},
        {"key": "cedida",               "label": "Cedida",               "tone": "lo"},
        {"key": "propietario_informal", "label": "Propietario informal", "tone": "alert"}
      ],
      "lens": "La alta proporción de vivienda sin título formal en NSE D/E bloquea el seguro tradicional de inmueble, pero no el de contenido ni el paramétrico de ingreso.",
      "reco": "Separar el seguro de ingreso/emergencia familiar de la exigencia de título de propiedad."
    },
    {
      "id": "datos_ia",
      "tema": "canales_ia",
      "label": "¿Compartirías tus datos de conducta con una aseguradora para pricing con IA?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "disposicion_compartir_datos_pricing",
      "favorable": "alta",
      "cats": [
        {"key": "alta",  "label": "Sí, sin problema", "tone": "hi"},
        {"key": "media", "label": "Con reservas",     "tone": "mid"},
        {"key": "baja",  "label": "No",               "tone": "alert"}
      ],
      "lens": "Confiar en la IA en abstracto no implica compartir datos reales: solo ~15% tiene alta disposición conductual cuando pesa la desconfianza en aseguradoras.",
      "reco": "Ofrecer descuento o beneficio tangible reversible y explicar explícitamente que los datos no se usan para subir prima ni rechazar reclamos."
    },
    {
      "id": "contacto_optin_vs_frio",
      "tema": "canales_ia",
      "label": "Si te contactan por teléfono sin haberlo pedido para ofrecer un seguro, ¿cómo reaccionas?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "escucha",
      "umbral_hi": 1.6, "umbral_mid": 0.2, "escala": 0.75,
      "cats": [
        {"key": "escucha", "label": "Escucho la oferta",     "tone": "hi"},
        {"key": "molesto", "label": "Me incomoda / cuelgo",  "tone": "mid"},
        {"key": "rechazo", "label": "Bloqueo / desconfío más","tone": "alert"}
      ],
      "pesos": {
        "confianza_aseguradora": {"confia_plena": 1.0, "neutral": 0.0, "desconfia": -1.2},
        "canal_preferido": {"broker_corredor": 0.5, "bancaseguros": 0.2, "directo_digital": -0.5, "ninguno": -0.8},
        "generacion": {"Gen_Z_18_27": -0.7, "Millennial_28_43": -0.4, "Gen_X_44_59": 0.1, "Boomer_60_mas": 0.4}
      },
      "lens": "La llamada fría erosiona aún más la confianza en segmentos jóvenes y escépticos; el consentimiento expreso (opt-in) cambia el marco de la conversación.",
      "reco": "Migrar a captación opt-in vía herramientas útiles (cotizador, guía de salud) o referidos con permiso previo."
    },
    {
      "id": "ia_en_siniestros",
      "tema": "canales_ia",
      "label": "¿Aceptarías que una IA evalúe y apruebe tu reclamo de siniestro automáticamente?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 1.1, "umbral_mid": -0.4, "escala": 0.8,
      "cats": [
        {"key": "si",         "label": "Sí, si paga más rápido", "tone": "hi"},
        {"key": "si_apela",   "label": "Solo con revisión humana","tone": "mid"},
        {"key": "no",         "label": "No, desconfío de la IA", "tone": "alert"}
      ],
      "pesos": {
        "apertura_datos_ia": {"alta": 0.9, "media": 0.1, "baja": -0.9},
        "confianza_aseguradora": {"confia_plena": 0.9, "neutral": 0.0, "desconfia": -1.0},
        "experiencia_siniestro": {"positiva": 0.5, "ninguna": 0.0, "negativa_propia_o_cercana": -0.8}
      },
      "lens": "La IA para aprobar rápido es bienvenida, pero la IA que rechaza sin humano detona rechazo inmediato y riesgo reputacional (caso Lemonade F-168).",
      "reco": "Usar IA solo para aprobación exprés y derivar todo rechazo o caso dudoso a un humano que explique con claridad."
    },
    {
      "id": "whatsapp_compra",
      "tema": "canales_ia",
      "label": "¿Cotizarías y contratarías un seguro sencillo directamente por WhatsApp?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 0.9, "umbral_mid": -0.5, "escala": 0.75,
      "cats": [
        {"key": "si",        "label": "Sí, por WhatsApp",    "tone": "hi"},
        {"key": "solo_info", "label": "Solo cotizar / info", "tone": "mid"},
        {"key": "no",        "label": "No, no me da seguridad","tone": "alert"}
      ],
      "pesos": {
        "acceso_digital": {"alta": 1.1, "media": 0.2, "baja": -1.2},
        "confianza_aseguradora": {"confia_plena": 0.8, "neutral": 0.0, "desconfia": -0.7},
        "generacion": {"Gen_Z_18_27": 0.6, "Millennial_28_43": 0.5, "Gen_X_44_59": 0.0, "Boomer_60_mas": -0.7}
      },
      "lens": "WhatsApp reduce drásticamente la fricción de entrada, pero el pago requiere cuenta verificada y respaldo visible de marca.",
      "reco": "Usar WhatsApp verificado para cotizar y emitir microseguros, con enlace de pago oficial y póliza inmediata en PDF."
    },
    {
      "id": "microseguro",
      "tema": "microseguros",
      "label": "¿Contratarías un microseguro de S/ 5–15 al mes?",
      "origen": "variable_calibrada",
      "tipo": "campo",
      "campo": "propension_microseguro",
      "favorable": "alta",
      "cats": [
        {"key": "alta",  "label": "Alta propensión",  "tone": "hi"},
        {"key": "media", "label": "Propensión media", "tone": "mid"},
        {"key": "baja",  "label": "Baja propensión",  "tone": "alert"}
      ],
      "lens": "La propensión a microseguros corre en paralelo a la tenencia tradicional: despega en NSE C/D, independientes, trabajadores de apps y alto acceso digital.",
      "reco": "Distribuir vía billeteras digitales con alta en dos pasos y cobertura inmediata de accidentes o salud ambulatoria."
    },
    {
      "id": "microseguro_yape",
      "tema": "microseguros",
      "label": "¿Activarías un microseguro en dos toques dentro de tu billetera digital (Yape/Plin)?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 0.9, "umbral_mid": -0.5, "escala": 0.75,
      "cats": [
        {"key": "si",        "label": "Sí, lo activaría",    "tone": "hi"},
        {"key": "lo_pensaria","label": "Lo evaluaría",       "tone": "mid"},
        {"key": "no",        "label": "No lo activaría",     "tone": "alert"}
      ],
      "pesos": {
        "propension_microseguro": {"alta": 1.1, "media": 0.1, "baja": -0.9},
        "acceso_digital": {"alta": 0.9, "media": 0.0, "baja": -1.2},
        "bancarizado": {"true": 0.5, "false": -0.6},
        "confianza_aseguradora": {"confia_plena": 0.5, "neutral": 0.0, "desconfia": -0.5}
      },
      "lens": "Embeber el microseguro en la billetera elimina la fricción de pago y aprovecha la confianza transferida de la app financiera.",
      "reco": "Ofrecer activación opcional tras pagos frecuentes (transporte, farmacia) con cancelación en un clic."
    },
    {
      "id": "seguro_plataformas",
      "tema": "microseguros",
      "label": "¿Pagarías un seguro por día o por viaje de accidentes mientras trabajas en calle/app?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "favorable": "si",
      "umbral_hi": 1.0, "umbral_mid": -0.4, "escala": 0.75,
      "cats": [
        {"key": "si",        "label": "Sí, on-demand",       "tone": "hi"},
        {"key": "si_barato", "label": "Solo por céntimos",   "tone": "mid"},
        {"key": "no",        "label": "No me aplica / no",   "tone": "alert"}
      ],
      "pesos": {
        "trabajo_plataforma_digital": {"true": 1.8, "false": -0.4},
        "tenencia_vehiculo": {"moto_mototaxi": 0.8, "auto": 0.2, "ninguno": -0.5},
        "situacion_laboral": {"informal": 0.4, "independiente_microemprendedor": 0.5, "formal_dependiente": -0.8},
        "sesgo_presente": {"alto": -0.4, "medio": 0.0, "bajo": 0.3}
      },
      "lens": "El pago por turno o viaje calza con el ingreso diario variable de repartidores y conductores sin contrato laboral.",
      "reco": "Cobrar S/ 1–2 por día activo descontado de la billetera o liquidación de la plataforma."
    },
    {
      "id": "soat_cumplimiento",
      "tema": "microseguros",
      "label": "Si tienes vehículo, ¿mantienes el SOAT al día sin retrasos?",
      "origen": "regla_heuristica",
      "tipo": "logit_ordenado",
      "si_campo_igual": {"campo": "tenencia_vehiculo", "valor": "ninguno", "retorna": "no_aplica"},
      "favorable": "al_dia",
      "umbral_hi": 0.7, "umbral_mid": -0.7, "escala": 0.75,
      "cats": [
        {"key": "al_dia",    "label": "Sí, siempre al día",  "tone": "hi"},
        {"key": "intermit",  "label": "A veces vencido",     "tone": "mid"},
        {"key": "no_aplica", "label": "Sin vehículo / sin SOAT","tone": "lo"}
      ],
      "pesos": {
        "tenencia_vehiculo": {"auto": 1.5, "moto_mototaxi": -1.1, "ninguno": -3.0},
        "nse": {"A": 0.8, "B": 0.5, "C": 0.1, "D": -0.4, "E": -0.7},
        "sesgo_presente": {"alto": -0.5, "medio": 0.0, "bajo": 0.3}
      },
      "lens": "En autos el cumplimiento es alto (~90%), pero en motos y mototaxis 4 de cada 5 operan sin SOAT por prima alta y siniestralidad elevada.",
      "reco": "Explorar fraccionamiento mensual o incentivos de manejo seguro para motos en Costa, Sierra y Selva."
    }
  ]
};
