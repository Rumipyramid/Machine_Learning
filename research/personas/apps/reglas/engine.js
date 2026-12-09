/* =============================================================================
 * Motor unificado de usuarios sintéticos de seguros (Perú) — lapuerta v1.6
 * - Port JS exacto de synthetic_user_schema.json v1.5/v1.6 (27 variables)
 * - Evaluador declarativo de preguntas_lapuerta.json (26 preguntas en 6 temas)
 * - Simulador de Ofertas y Comparador A/B (ramo, precio S/, canal, palancas)
 * - Analizador de mensajes y guiones (barreras conductuales por segmento)
 * - Generador de anclas situacionales para entrevistas paralelas con IA
 * Sin dependencias. Usable en navegador (window.SynthEngine) y en Node (require).
 * ========================================================================== */
(function (root) {
  "use strict";

  var TONE = { hi: "#111111", mid: "#7a7a7a", lo: "#bcbcbc", alert: "#ff3b00" };
  var LABELS = {
    Gen_Z_18_27: "Gen Z (18-27)", Millennial_28_43: "Millennial (28-43)",
    Gen_X_44_59: "Gen X (44-59)", Boomer_60_mas: "Boomer (60+)",
    Lima_Metropolitana: "Lima Metro", Resto_Costa: "Resto Costa", Sierra: "Sierra", Selva: "Selva",
    directo_digital: "Directo/Digital", bancaseguros: "Bancaseguros",
    broker_corredor: "Broker", ninguno: "Ninguno"
  };
  function lbl(v) { return LABELS[v] || String(v); }

  function mulberry32(seed) {
    var a = seed >>> 0;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function gauss(rng, mean, sd) {
    var u = 1 - rng(), v = rng();
    return mean + sd * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
  }
  function pick(rng, dist) {
    var r = rng(), acc = 0, keys = Object.keys(dist);
    for (var i = 0; i < keys.length; i++) { acc += dist[keys[i]]; if (r < acc) return keys[i]; }
    return keys[keys.length - 1];
  }
  function normPick(rng, obj) {
    var tot = 0, out = {}, ks = Object.keys(obj);
    for (var i = 0; i < ks.length; i++) tot += obj[ks[i]];
    for (var j = 0; j < ks.length; j++) out[ks[j]] = obj[ks[j]] / (tot || 1);
    return pick(rng, out);
  }
  function sigmoid(x) { return 1 / (1 + Math.exp(-x)); }
  function orderedLogit(rng, score, uHi, uMid, escala, labels) {
    labels = labels || ["alta", "media", "baja"];
    var pHi = sigmoid((score - uHi) / escala);
    var pHiMid = sigmoid((score - uMid) / escala);
    var r = rng();
    if (r < pHi) return labels[0];
    if (r < pHiMid) return labels[1];
    return labels[2];
  }
  function sampleEdad(rng, gen) {
    if (gen === "Gen_Z_18_27") return 18 + Math.floor(rng() * 10);
    if (gen === "Millennial_28_43") return 28 + Math.floor(rng() * 16);
    if (gen === "Gen_X_44_59") return 44 + Math.floor(rng() * 16);
    var lo = 60, hi = 85, mode = 64, u = rng(), c = (mode - lo) / (hi - lo);
    var val = u < c ? lo + Math.sqrt(u * (hi - lo) * (mode - lo)) : hi - Math.sqrt((1 - u) * (hi - lo) * (hi - mode));
    return Math.round(val);
  }

  // ---- Distribuciones v1.5/v1.6 (claves exactas del schema JSON) ----
  var REG = { Lima_Metropolitana: .348, Resto_Costa: .231, Sierra: .308, Selva: .113 };
  var GEN_BY_REG = {
    Lima_Metropolitana: { Gen_Z_18_27: .185, Millennial_28_43: .285, Gen_X_44_59: .275, Boomer_60_mas: .255 },
    Resto_Costa:        { Gen_Z_18_27: .195, Millennial_28_43: .280, Gen_X_44_59: .270, Boomer_60_mas: .255 },
    Sierra:             { Gen_Z_18_27: .200, Millennial_28_43: .265, Gen_X_44_59: .268, Boomer_60_mas: .267 },
    Selva:              { Gen_Z_18_27: .230, Millennial_28_43: .296, Gen_X_44_59: .260, Boomer_60_mas: .214 }
  };
  var NSE_BY_REG = {
    Lima_Metropolitana: { A: .026, B: .184, C: .455, D: .269, E: .066 },
    Resto_Costa:        { A: .004, B: .080, C: .285, D: .371, E: .260 },
    Sierra:             { A: .001, B: .032, C: .155, D: .332, E: .480 },
    Selva:              { A: .001, B: .025, C: .124, D: .290, E: .560 }
  };
  var HOGAR_BY_GEN = {
    Gen_Z_18_27:      { solo: .34, pareja_sin_hijos: .18, con_hijos: .20, con_adulto_mayor: .20, hijos_y_adulto_mayor: .08 },
    Millennial_28_43: { solo: .18, pareja_sin_hijos: .18, con_hijos: .40, con_adulto_mayor: .10, hijos_y_adulto_mayor: .14 },
    Gen_X_44_59:      { solo: .12, pareja_sin_hijos: .14, con_hijos: .38, con_adulto_mayor: .14, hijos_y_adulto_mayor: .22 },
    Boomer_60_mas:    { solo: .20, pareja_sin_hijos: .32, con_hijos: .14, con_adulto_mayor: .22, hijos_y_adulto_mayor: .12 }
  };
  var EDU_BY_NSE = {
    A: { alta: .65, media: .30, baja: .05 }, B: { alta: .42, media: .43, baja: .15 },
    C: { alta: .22, media: .46, baja: .32 }, D: { alta: .10, media: .35, baja: .55 },
    E: { alta: .04, media: .20, baja: .76 }
  };
  var SESGO_BY_NSE = {
    A: { alto: .25, medio: .35, bajo: .40 }, B: { alto: .32, medio: .38, bajo: .30 },
    C: { alto: .41, medio: .37, bajo: .22 }, D: { alto: .48, medio: .35, bajo: .17 },
    E: { alto: .52, medio: .33, bajo: .15 }
  };
  var CANAL_BY_GEN = {
    Gen_Z_18_27:      { directo_digital: .50, bancaseguros: .25, broker_corredor: .15, ninguno: .10 },
    Millennial_28_43: { directo_digital: .42, bancaseguros: .30, broker_corredor: .20, ninguno: .08 },
    Gen_X_44_59:      { directo_digital: .28, bancaseguros: .32, broker_corredor: .30, ninguno: .10 },
    Boomer_60_mas:    { directo_digital: .18, bancaseguros: .30, broker_corredor: .38, ninguno: .14 }
  };
  var EXP_BY_NSE = {
    A: { ninguna: .28, positiva: .42, negativa_propia_o_cercana: .30 },
    B: { ninguna: .36, positiva: .32, negativa_propia_o_cercana: .32 },
    C: { ninguna: .46, positiva: .20, negativa_propia_o_cercana: .34 },
    D: { ninguna: .55, positiva: .12, negativa_propia_o_cercana: .33 },
    E: { ninguna: .62, positiva: .08, negativa_propia_o_cercana: .30 }
  };
  var EXPO = {
    Lima_Metropolitana: { alta: .85, media: .13, baja: .02 }, Resto_Costa: { alta: .70, media: .25, baja: .05 },
    Sierra: { alta: .40, media: .45, baja: .15 }, Selva: { alta: .20, media: .45, baja: .35 }
  };
  var NINO = {
    Lima_Metropolitana: { alta: .45, media: .38, baja: .17 }, Resto_Costa: { alta: .78, media: .17, baja: .05 },
    Sierra: { alta: .50, media: .35, baja: .15 }, Selva: { alta: .75, media: .20, baja: .05 }
  };
  var APERTURA = {
    Gen_Z_18_27: { alta: .55, media: .32, baja: .13 }, Millennial_28_43: { alta: .45, media: .35, baja: .20 },
    Gen_X_44_59: { alta: .32, media: .40, baja: .28 }, Boomer_60_mas: { alta: .22, media: .40, baja: .38 }
  };
  var CRONICA_P = { Gen_Z_18_27: .24, Millennial_28_43: .38, Gen_X_44_59: .58, Boomer_60_mas: .80 };
  var VIVIENDA = {
    A: { propietario_formal: .72, propietario_informal: .03, alquila: .20, cedida: .05 },
    B: { propietario_formal: .62, propietario_informal: .08, alquila: .22, cedida: .08 },
    C: { propietario_formal: .48, propietario_informal: .22, alquila: .20, cedida: .10 },
    D: { propietario_formal: .34, propietario_informal: .36, alquila: .18, cedida: .12 },
    E: { propietario_formal: .22, propietario_informal: .48, alquila: .12, cedida: .18 }
  };
  var LABORAL = {
    A: { formal_dependiente: .70, independiente_microemprendedor: .20, informal: .10 },
    B: { formal_dependiente: .55, independiente_microemprendedor: .25, informal: .20 },
    C: { formal_dependiente: .35, independiente_microemprendedor: .30, informal: .35 },
    D: { formal_dependiente: .20, independiente_microemprendedor: .28, informal: .52 },
    E: { formal_dependiente: .10, independiente_microemprendedor: .25, informal: .65 }
  };
  var FORMAL_REG = { Lima_Metropolitana: 1.15, Resto_Costa: 1.0, Sierra: .85, Selva: .80 };
  var PREVISION = {
    formal_dependiente: { AFP: .60, ONP: .30, ninguna: .10 },
    independiente_microemprendedor: { AFP: .25, ONP: .10, ninguna: .65 },
    informal: { AFP: .10, ONP: .05, ninguna: .85 }
  };
  var VEHICULO = {
    Lima_Metropolitana: { ninguno: .55, auto: .30, moto_mototaxi: .15 },
    Resto_Costa: { ninguno: .50, auto: .18, moto_mototaxi: .32 },
    Sierra: { ninguno: .55, auto: .12, moto_mototaxi: .33 },
    Selva: { ninguno: .40, auto: .10, moto_mototaxi: .50 }
  };
  var VEH_NSE = {
    A: { ninguno: .30, auto: 3.50, moto_mototaxi: .25 }, B: { ninguno: .60, auto: 2.40, moto_mototaxi: .55 },
    C: { ninguno: .95, auto: 1.15, moto_mototaxi: 1.00 }, D: { ninguno: 1.15, auto: .40, moto_mototaxi: 1.25 },
    E: { ninguno: 1.30, auto: .15, moto_mototaxi: 1.20 }
  };
  var DISP_DATOS = {
    alta:  { confia_plena: { alta: .45, media: .35, baja: .20 }, neutral: { alta: .30, media: .40, baja: .30 }, desconfia: { alta: .10, media: .30, baja: .60 } },
    media: { confia_plena: { alta: .25, media: .40, baja: .35 }, neutral: { alta: .15, media: .35, baja: .50 }, desconfia: { alta: .05, media: .20, baja: .75 } },
    baja:  { confia_plena: { alta: .10, media: .25, baja: .65 }, neutral: { alta: .05, media: .15, baja: .80 }, desconfia: { alta: .02, media: .08, baja: .90 } }
  };
  var DRV = {
    nse: { A: 1.6, B: 1.0, C: 0.2, D: -0.4, E: -0.9 },
    edu: { alta: 0.9, media: 0.2, baja: -0.5 },
    sesgo: { alto: -0.7, medio: -0.1, bajo: 0.5 },
    conf: { confia_plena: 0.6, neutral: 0.0, desconfia: -0.5 },
    lab: { formal_dependiente: 0.5, independiente_microemprendedor: 0.1, informal: -0.5 },
    banc: { true: 0.4, false: -0.2 },
    veh: { auto: 0.5, moto_mototaxi: -0.1, ninguno: 0.0 },
    prev: { AFP: 0.2, ONP: 0.0, ninguna: -0.2 },
    intercepto: -0.05
  };
  var P_VOL = { A: .75, B: .60, C: .40, D: .25, E: .15 };

  function makeUser(rng, idx) {
    var region = pick(rng, REG);
    var generacion = pick(rng, GEN_BY_REG[region]);
    var edad = sampleEdad(rng, generacion);
    var genero = rng() < .505 ? "mujer" : "hombre";
    var nse = pick(rng, NSE_BY_REG[region]);
    var hogar = pick(rng, HOGAR_BY_GEN[generacion]);
    var edu = pick(rng, EDU_BY_NSE[nse]);
    var sesgo = pick(rng, SESGO_BY_NSE[nse]);
    var canal = pick(rng, CANAL_BY_GEN[generacion]);
    var expSiniestro = pick(rng, EXP_BY_NSE[nse]);
    var exposicion = pick(rng, EXPO[region]);
    var nino = pick(rng, NINO[region]);
    var apertura = pick(rng, APERTURA[generacion]);
    var cronica = rng() < CRONICA_P[generacion];
    var vivienda = pick(rng, VIVIENDA[nse]);

    var laboral = normPick(rng, {
      formal_dependiente: Math.max(.02, LABORAL[nse].formal_dependiente * FORMAL_REG[region]),
      independiente_microemprendedor: LABORAL[nse].independiente_microemprendedor,
      informal: LABORAL[nse].informal
    });
    var prevision = pick(rng, PREVISION[laboral]);
    var vehiculo = normPick(rng, {
      ninguno: VEHICULO[region].ninguno * VEH_NSE[nse].ninguno,
      auto: VEHICULO[region].auto * VEH_NSE[nse].auto,
      moto_mototaxi: VEHICULO[region].moto_mototaxi * VEH_NSE[nse].moto_mototaxi
    });

    var sAcc = -0.1
      + ({ Lima_Metropolitana: 1.0, Resto_Costa: 0.4, Sierra: -0.2, Selva: -0.6 })[region]
      + ({ A: 1.2, B: 0.8, C: 0.2, D: -0.4, E: -0.8 })[nse]
      + ({ Gen_Z_18_27: 0.8, Millennial_28_43: 0.5, Gen_X_44_59: 0.0, Boomer_60_mas: -0.6 })[generacion]
      + (genero === "mujer" ? -0.08 : 0.08);
    var acceso = orderedLogit(rng, sAcc, 0.7, -0.4, 0.65);

    var sBanc = 0.48
      + ({ A: 2.0, B: 1.3, C: 0.4, D: -0.3, E: -0.9 })[nse]
      + ({ Lima_Metropolitana: 0.5, Resto_Costa: 0.1, Sierra: -0.2, Selva: -0.3 })[region]
      + ({ alta: 0.8, media: 0.1, baja: -0.7 })[acceso]
      + (genero === "mujer" ? -0.06 : 0.06);
    var bancarizado = rng() < sigmoid(sBanc);

    var sPlat = -3.15
      + ({ informal: 0.6, independiente_microemprendedor: 0.8, formal_dependiente: -1.5 })[laboral]
      + ({ Gen_Z_18_27: 0.8, Millennial_28_43: 0.5, Gen_X_44_59: -0.4, Boomer_60_mas: -1.5 })[generacion]
      + ({ alta: 0.6, media: 0.0, baja: -1.0 })[acceso];
    var plataforma = rng() < sigmoid(sPlat);

    var shift = ({ broker_corredor: .14, directo_digital: -.03, bancaseguros: 0, ninguno: -.04 })[canal]
      + ({ positiva: .22, ninguna: .02, negativa_propia_o_cercana: -.20 })[expSiniestro]
      + ({ alta: .06, media: .01, baja: -.03 })[edu]
      + ({ A: .06, B: .03, C: 0, D: -.02, E: -.03 })[nse];
    var confianza = normPick(rng, {
      desconfia: Math.max(.02, Math.min(.88, .48 - shift)),
      neutral: .29,
      confia_plena: Math.max(.02, Math.min(.85, .23 + shift))
    });
    var disposicionDatos = pick(rng, DISP_DATOS[apertura][confianza]);

    var score = DRV.intercepto + DRV.nse[nse] + DRV.edu[edu] + DRV.sesgo[sesgo] + DRV.conf[confianza]
      + DRV.lab[laboral] + DRV.banc[bancarizado ? "true" : "false"] + DRV.veh[vehiculo] + DRV.prev[prevision];
    var tenencia;
    if (rng() >= sigmoid(score)) tenencia = "ninguno";
    else {
      var pv = P_VOL[nse];
      if (laboral === "formal_dependiente") pv *= 0.7;
      if (vehiculo === "auto") pv *= 0.85;
      tenencia = (rng() < pv) ? "voluntario" : "solo_obligatorio";
    }

    var base = .033 * 0.85, mult = 1;
    mult *= ({ A: 4, B: 2.5, C: 1, D: .4, E: .2 })[nse];
    mult *= ({ alta: 1.4, media: 1, baja: .6 })[exposicion];
    mult *= ({ alta: 1.15, media: 1, baja: .85 })[nino];
    mult *= ({ voluntario: 3, solo_obligatorio: .8, ninguno: .1 })[tenencia];
    mult *= ({ propietario_formal: 1.6, propietario_informal: .5, alquila: .45, cedida: .35 })[vivienda];
    var desastres = rng() < Math.min(.95, base * mult);

    var tieneDep = hogar === "con_hijos" || hogar === "con_adulto_mayor" || hogar === "hijos_y_adulto_mayor";
    var meanWtp = (tenencia === "ninguno" ? .66 : 1.05) + (cronica ? .08 : 0) + (tieneDep ? .05 : 0);
    var wtp = Math.max(0, Math.round(gauss(rng, meanWtp, tenencia === "ninguno" ? .18 : .20) * 1000) / 1000);

    var sMic = -0.1
      + ({ A: -0.3, B: 0.0, C: 0.5, D: 0.4, E: -0.2 })[nse]
      + ({ informal: 0.5, independiente_microemprendedor: 0.4, formal_dependiente: -0.2 })[laboral]
      + ({ alta: 0.5, media: 0.1, baja: -0.5 })[acceso]
      + (plataforma ? 0.6 : 0.0)
      + ({ alto: -0.4, medio: 0.0, bajo: 0.3 })[sesgo];
    var microseguro = orderedLogit(rng, sMic, 0.85, -0.45, 0.6);

    return {
      id: "p" + idx, generacion: generacion, edad: edad, genero: genero, nse: nse, region: region,
      composicion_hogar: hogar, educacion_financiera: edu, sesgo_presente: sesgo, canal_preferido: canal,
      experiencia_siniestro: expSiniestro, situacion_laboral: laboral, cobertura_previsional: prevision,
      tenencia_vehiculo: vehiculo, tenencia_vivienda: vivienda, acceso_digital: acceso, bancarizado: bancarizado,
      trabajo_plataforma_digital: plataforma, enfermedad_cronica: cronica, exposicion_riesgo_sismico: exposicion,
      exposicion_inundacion_nino: nino, apertura_datos_ia: apertura, confianza_aseguradora: confianza,
      disposicion_compartir_datos_pricing: disposicionDatos, tenencia_seguro: tenencia,
      seguro_desastres_naturales: desastres, wtp_ratio: wtp, propension_microseguro: microseguro
    };
  }

  function generate(n, seed) {
    var rng = mulberry32(seed | 0), out = [];
    for (var i = 0; i < n; i++) out.push(makeUser(rng, i));
    return out;
  }

  var DIM = {
    nse: ["A", "B", "C", "D", "E"],
    generacion: ["Gen_Z_18_27", "Millennial_28_43", "Gen_X_44_59", "Boomer_60_mas"],
    region: ["Lima_Metropolitana", "Resto_Costa", "Sierra", "Selva"],
    canal_preferido: ["directo_digital", "bancaseguros", "broker_corredor", "ninguno"]
  };

  function applyFilters(users, f) {
    f = f || {};
    return users.filter(function (u) {
      return (!f.nse || !f.nse.length || f.nse.indexOf(u.nse) >= 0)
        && (!f.generacion || !f.generacion.length || f.generacion.indexOf(u.generacion) >= 0)
        && (!f.region || !f.region.length || f.region.indexOf(u.region) >= 0)
        && (!f.canal_preferido || !f.canal_preferido.length || f.canal_preferido.indexOf(u.canal_preferido) >= 0);
    });
  }

  // ---- Evaluador declarativo del catálogo preguntas_lapuerta.json ----
  function normVal(v) {
    if (typeof v === "boolean") return v ? "true" : "false";
    return String(v);
  }

  function evalQuestion(users, qDef, seed) {
    var rng = mulberry32((seed | 0) + 9973);
    var keys = qDef.cats.map(function (c) { return c.key; });
    return users.map(function (u) {
      if (qDef.tipo === "campo") return normVal(u[qDef.campo]);
      if (qDef.si_campo_igual && normVal(u[qDef.si_campo_igual.campo]) === String(qDef.si_campo_igual.valor)) {
        return qDef.si_campo_igual.retorna;
      }
      var s = qDef.intercepto || 0;
      var pesos = qDef.pesos || {};
      Object.keys(pesos).forEach(function (f) {
        var v = normVal(u[f]);
        if (pesos[f][v] !== undefined) s += pesos[f][v];
      });
      return orderedLogit(rng, s, qDef.umbral_hi !== undefined ? qDef.umbral_hi : 1.2,
        qDef.umbral_mid !== undefined ? qDef.umbral_mid : -0.4, qDef.escala || 0.75, keys);
    });
  }

  function tallyAnswers(answers, cats) {
    var counts = {}; cats.forEach(function (c) { counts[c.key] = 0; });
    answers.forEach(function (a) { if (counts[a] !== undefined) counts[a]++; });
    var n = answers.length || 1;
    return cats.map(function (c) {
      return {
        key: c.key, label: c.label, color: c.color || TONE[c.tone] || "#111111",
        value: counts[c.key], pct: Math.round(1000 * counts[c.key] / n) / 10
      };
    });
  }

  function breakdownAnswers(users, answers, dim, cats) {
    var levels = DIM[dim] || [];
    return levels.map(function (lv) {
      var subA = [];
      for (var i = 0; i < users.length; i++) if (users[i][dim] === lv) subA.push(answers[i]);
      return { level: lbl(lv), raw: lv, n: subA.length, cats: tallyAnswers(subA, cats) };
    }).filter(function (r) { return r.n > 0; });
  }

  // ---- Simulador de Ofertas & Comparador A/B (sin API) ----
  var REF_PRICE = { salud: 180, vida: 120, auto_soat: 95, hogar_nino: 55, microseguro: 12 };
  var NSE_BUDGET = { A: 350, B: 180, C: 75, D: 30, E: 14 };
  var OFFER_CATS = [
    { key: "si", label: "Contrataría", tone: "hi" },
    { key: "condiciones", label: "Con condiciones", tone: "mid" },
    { key: "no", label: "Rechazaría", tone: "alert" }
  ];

  function simulateOffer(users, offer, seed) {
    var rng = mulberry32((seed | 0) + 4242);
    var price = Math.max(1, Number(offer.precio) || 20);
    var ramo = offer.ramo || "salud";
    var canal = offer.canal || "whatsapp";
    var pal = offer.palancas || {};

    var answers = users.map(function (u) {
      var s = -0.35;
      // Sensibilidad al precio relativa a presupuesto por NSE y WTP
      var affordable = NSE_BUDGET[u.nse] * u.wtp_ratio;
      var ratio = price / Math.max(5, affordable);
      s += Math.max(-2.4, Math.min(1.6, 1.0 - Math.log(ratio + 0.35) * 1.15));

      // Calce del ramo con el perfil real
      if (ramo === "salud") {
        s += u.enfermedad_cronica ? 0.65 : 0.0;
        s += (u.composicion_hogar !== "solo" && u.composicion_hogar !== "pareja_sin_hijos") ? 0.45 : 0.0;
      } else if (ramo === "vida") {
        s += (u.composicion_hogar === "con_hijos" || u.composicion_hogar === "hijos_y_adulto_mayor") ? 0.85 : -0.45;
      } else if (ramo === "auto_soat") {
        s += u.tenencia_vehiculo === "auto" ? 1.1 : (u.tenencia_vehiculo === "moto_mototaxi" ? 0.35 : -1.8);
      } else if (ramo === "hogar_nino") {
        s += u.exposicion_inundacion_nino === "alta" ? 0.65 : (u.exposicion_riesgo_sismico === "alta" ? 0.35 : -0.4);
        s += u.tenencia_vivienda === "propietario_formal" ? 0.5 : (u.tenencia_vivienda === "propietario_informal" ? -0.15 : -0.4);
      } else if (ramo === "microseguro") {
        s += ({ alta: 0.9, media: 0.1, baja: -0.7 })[u.propension_microseguro];
        s += u.trabajo_plataforma_digital ? 0.55 : 0;
      }

      // Calce de canal
      if (canal === "whatsapp" || canal === "app_yape") {
        s += ({ alta: 0.55, media: 0.05, baja: -0.95 })[u.acceso_digital];
        if (canal === "app_yape") s += u.bancarizado ? 0.35 : -0.45;
      } else if (canal === "web_directa") {
        s += ({ alta: 0.45, media: -0.15, baja: -1.1 })[u.acceso_digital];
      } else if (canal === "banco") {
        s += u.bancarizado ? 0.5 : -1.2;
      } else if (canal === "corredor") {
        s += u.canal_preferido === "broker_corredor" ? 0.75 : (u.nse === "A" || u.nse === "B" ? 0.35 : -0.35);
      }

      // Confianza, experiencia y sesgo del presente
      s += ({ confia_plena: 0.85, neutral: 0.0, desconfia: -0.85 })[u.confianza_aseguradora];
      s += ({ positiva: 0.35, ninguna: 0.0, negativa_propia_o_cercana: -0.55 })[u.experiencia_siniestro];
      s += ({ alto: -0.55, medio: -0.1, bajo: 0.35 })[u.sesgo_presente];

      // Palancas conductuales activadas
      if (pal.teleconsulta_incluida && (ramo === "salud" || ramo === "microseguro")) s += 0.38;
      if (pal.pago_parametrico) s += (u.experiencia_siniestro === "negativa_propia_o_cercana" ? 0.55 : 0.32);
      if (pal.prueba_siniestros) s += (u.confianza_aseguradora === "desconfia" ? 0.55 : 0.2);
      if (pal.sin_letra_chica) s += (u.educacion_financiera === "baja" ? 0.42 : 0.22);
      if (pal.debito_flexible) s += (u.sesgo_presente === "alto" ? 0.38 : 0.15);
      if (pal.humano_disponible) s += (u.generacion === "Boomer_60_mas" || u.generacion === "Gen_X_44_59" ? 0.45 : 0.2);

      return orderedLogit(rng, s, 1.15, -0.35, 0.75, ["si", "condiciones", "no"]);
    });

    var dist = tallyAnswers(answers, OFFER_CATS);
    return {
      answers: answers, dist: dist,
      acceptPct: dist[0].pct, condPct: dist[1].pct, noPct: dist[2].pct,
      byNse: breakdownAnswers(users, answers, "nse", OFFER_CATS),
      byRegion: breakdownAnswers(users, answers, "region", OFFER_CATS),
      byGen: breakdownAnswers(users, answers, "generacion", OFFER_CATS)
    };
  }

  // ---- Analizador de mensajes y guiones (sin API) ----
  var MSG_CATS = [
    { key: "avanza", label: "Responde / avanza", tone: "hi" },
    { key: "duda",   label: "Duda / pide aclarar", tone: "mid" },
    { key: "frena",  label: "Ignora / rechaza", tone: "alert" }
  ];

  function stressTestMessage(users, text, seed) {
    var t = (text || "").toLowerCase();
    var hasJargon = /(coaseguro|deducible|carencia|preexistencia|indemnizaci|p[oó]liza|siniestralidad|exclusi[oó]n|prima neta)/.test(t);
    var hasPrice = /(s\/|soles|\b\d+\s*(al mes|mensual|diario|por d[ií]a))/.test(t);
    var hasProof = /(pagamos|horas|d[ií]as|sin tr[aá]mites|garant[ií]a|autom[aá]tic|comprobado|transparen)/.test(t);
    var hasDigital = /(whatsapp|app|yape|plin|100% digital|sin llamar|en l[ií]nea|web)/.test(t);
    var hasHuman = /(asesor|humano|persona|m[eé]dico|llamar|acompa[ñn]a)/.test(t);
    var hasFamily = /(familia|hijos|padres|mam[aá]|pap[aá]|adulto mayor|hogar)/.test(t);
    var hasUrgency = /(solo hoy|[uú]ltimo d[ií]a|ahora mismo|no esperes|gratis|aprovecha)/.test(t);
    var hasAI = /(inteligencia artificial|\bia\b|algoritmo|datos|telemetr)/.test(t);

    var rng = mulberry32((seed | 0) + 7171);
    var answers = users.map(function (u) {
      var s = -0.1;
      s += ({ confia_plena: 0.75, neutral: 0.0, desconfia: -0.85 })[u.confianza_aseguradora];
      s += ({ alto: -0.5, medio: -0.1, bajo: 0.3 })[u.sesgo_presente];
      if (hasJargon) s += ({ baja: -1.0, media: -0.45, alta: 0.0 })[u.educacion_financiera];
      if (hasPrice) s += 0.35;
      if (hasProof) s += (u.experiencia_siniestro === "negativa_propia_o_cercana" ? 0.65 : 0.35);
      if (hasDigital) s += ({ alta: 0.45, media: 0.0, baja: -0.85 })[u.acceso_digital];
      if (hasHuman) s += (u.generacion === "Boomer_60_mas" || u.generacion === "Gen_X_44_59" ? 0.5 : 0.2);
      if (hasFamily) s += (u.composicion_hogar !== "solo" ? 0.45 : -0.1);
      if (hasUrgency) s += (u.confianza_aseguradora === "desconfia" ? -0.45 : 0.1);
      if (hasAI) s += ({ alta: 0.35, media: -0.1, baja: -0.65 })[u.disposicion_compartir_datos_pricing];
      return orderedLogit(rng, s, 0.95, -0.45, 0.75, ["avanza", "duda", "frena"]);
    });

    var barriers = [], suggestions = [];
    if (hasJargon) {
      barriers.push("Jerga técnica sin traducir (coaseguro/deducible/carencia): bloquea a la mitad de la muestra con educación financiera baja.");
      suggestions.push("Reemplaza los términos técnicos por montos concretos en soles ('tú pagas S/ 25 por consulta').");
    }
    if (!hasProof) {
      barriers.push("Sin prueba de cumplimiento: el 48% desconfía y ~1 de cada 3 recuerda un mal siniestro (SBS 2023 F-1).");
      suggestions.push("Agrega una garantía concreta de tiempo de pago o un ejemplo real de cómo se cobra.");
    }
    if (hasDigital && !hasHuman) {
      barriers.push("Flujo 100% digital sin salida humana: excluye a personas con acceso digital bajo y frena a mayores de 45 años.");
      suggestions.push("Incluye explícitamente una opción humana disponible ('y si prefieres, te atiende una persona').");
    }
    if (!hasPrice) {
      barriers.push("Precio oculto: cuando no hay cifra clara, la gente imagina un seguro caro y posterga la decisión.");
      suggestions.push("Declara un precio de entrada claro desde la primera línea ('desde S/ 12 al mes').");
    }
    if (hasUrgency) {
      barriers.push("Tono de urgencia comercial ('solo hoy / aprovecha'): activa defensas en el segmento que ya desconfía.");
      suggestions.push("Cambia la urgencia artificial por un beneficio verificable y salida sin penalidad.");
    }
    if (hasAI) {
      barriers.push("Mención directa a IA o datos: solo ~15% comparte datos de conducta sin reservas.");
      suggestions.push("Vende el resultado (rapidez, respuesta en 2 minutos) y explica qué NO se hace con los datos.");
    }
    if (!hasFamily) {
      suggestions.push("Cerca del 60% vive con hijos o adultos mayores: prueba abrir con 'para ti o tu familia'.");
    }

    var dist = tallyAnswers(answers, MSG_CATS);
    return {
      answers: answers, dist: dist, barriers: barriers, suggestions: suggestions,
      signals: { hasJargon: hasJargon, hasPrice: hasPrice, hasProof: hasProof, hasDigital: hasDigital, hasHuman: hasHuman, hasFamily: hasFamily, hasUrgency: hasUrgency, hasAI: hasAI },
      byNse: breakdownAnswers(users, answers, "nse", MSG_CATS),
      byGen: breakdownAnswers(users, answers, "generacion", MSG_CATS)
    };
  }

  function buildSituationalAnchor(u) {
    var hogar = ({
      solo: "vive solo/a", pareja_sin_hijos: "vive en pareja sin hijos",
      con_hijos: "tiene hijos a cargo", con_adulto_mayor: "convive o cuida a un adulto mayor",
      hijos_y_adulto_mayor: "tiene hijos y un adulto mayor en casa"
    })[u.composicion_hogar] || "";
    var exp = ({
      positiva: "tuvo una buena experiencia con un siniestro previo",
      negativa_propia_o_cercana: "recuerda una mala experiencia (propia o familiar) en la que una aseguradora demoró o no pagó",
      ninguna: "nunca ha pasado por un siniestro"
    })[u.experiencia_siniestro] || "";
    var extras = [];
    if (u.enfermedad_cronica) extras.push("maneja una condición crónica de salud");
    if (u.trabajo_plataforma_digital) extras.push("trabaja en apps de reparto/movilidad sin cobertura laboral");
    if (u.tenencia_vehiculo === "moto_mototaxi") extras.push("usa moto/mototaxi");
    else if (u.tenencia_vehiculo === "auto") extras.push("tiene auto");
    return "Persona de " + u.edad + " años (" + u.genero + ", NSE " + u.nse + ", " + lbl(u.region) + "): "
      + [hogar, exp, extras.join(", ")].filter(Boolean).join("; ") + ".";
  }

  var api = {
    TONE: TONE, DIM: DIM, LABELS: LABELS, lbl: lbl,
    REF_PRICE: REF_PRICE, OFFER_CATS: OFFER_CATS, MSG_CATS: MSG_CATS,
    generate: generate, applyFilters: applyFilters,
    evalQuestion: evalQuestion, tallyAnswers: tallyAnswers, breakdownAnswers: breakdownAnswers,
    simulateOffer: simulateOffer, stressTestMessage: stressTestMessage,
    buildSituationalAnchor: buildSituationalAnchor
  };

  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.SynthEngine = api;
})(typeof window !== "undefined" ? window : globalThis);
