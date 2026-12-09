/* =============================================================================
 * Motor de usuarios sintéticos de seguros (Perú) — lapuerta v1.5
 * - Port JS fiel de synthetic_user_schema.json v1.5 (27 variables)
 * - Correlaciones: generacion|region, nse|region (APEIM 2025 F-1204),
 *   educacion|nse, sesgo|nse, canal|generacion, vehiculo|region+nse,
 *   laboral|nse+region, confianza|canal+experiencia_siniestro+edu+nse
 * - Logit ordenado estocástico en acceso digital, microseguros y reglas heuristicas
 * - Distinción explícita entre variable_calibrada y regla_heuristica
 * Sin dependencias. Usable en navegador (window.SynthEngine) y en Node (require).
 * ========================================================================== */
(function (root) {
  "use strict";

  // ---- Paleta brutalista (tinta, grises estructurales, naranja señal) ----
  var C = {
    green: "#111111", teal: "#555555", amber: "#8c8c8c",
    red: "#ff3b00", gray: "#b8b8b8", blue: "#111111"
  };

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
    if (gen === "Gen Z (18-27)") return 18 + Math.floor(rng() * 10);
    if (gen === "Millennial (28-43)") return 28 + Math.floor(rng() * 16);
    if (gen === "Gen X (44-59)") return 44 + Math.floor(rng() * 16);
    var lo = 60, hi = 85, mode = 64, u = rng(), c = (mode - lo) / (hi - lo);
    var val = u < c ? lo + Math.sqrt(u * (hi - lo) * (mode - lo)) : hi - Math.sqrt((1 - u) * (hi - lo) * (hi - mode));
    return Math.round(val);
  }

  // ---- Distribuciones v1.5 ----
  var M = {
    generacion: { "Gen Z (18-27)": .197, "Millennial (28-43)": .279, "Gen X (44-59)": .270, "Boomer (60+)": .254 },
    genero: { mujer: .505, hombre: .495 },
    region: { "Lima Metro": .348, "Resto Costa": .231, "Sierra": .308, "Selva": .113 },
    nse: { A: .010, B: .094, C: .281, D: .313, E: .302 },
    canal: { "Directo/Digital": .34, "Bancaseguros": .30, "Broker": .26, "Ninguno": .10 }
  };
  var GEN_BY_REG = {
    "Lima Metro": { "Gen Z (18-27)": .185, "Millennial (28-43)": .285, "Gen X (44-59)": .275, "Boomer (60+)": .255 },
    "Resto Costa": { "Gen Z (18-27)": .195, "Millennial (28-43)": .280, "Gen X (44-59)": .270, "Boomer (60+)": .255 },
    "Sierra": { "Gen Z (18-27)": .200, "Millennial (28-43)": .265, "Gen X (44-59)": .268, "Boomer (60+)": .267 },
    "Selva": { "Gen Z (18-27)": .230, "Millennial (28-43)": .296, "Gen X (44-59)": .260, "Boomer (60+)": .214 }
  };
  var NSE_BY_REG = {
    "Lima Metro": { A: .026, B: .184, C: .455, D: .269, E: .066 },
    "Resto Costa": { A: .004, B: .080, C: .285, D: .371, E: .260 },
    "Sierra": { A: .001, B: .032, C: .155, D: .332, E: .480 },
    "Selva": { A: .001, B: .025, C: .124, D: .290, E: .560 }
  };
  var HOGAR_BY_GEN = {
    "Gen Z (18-27)": { solo: .34, pareja_sin_hijos: .18, con_hijos: .20, con_adulto_mayor: .20, hijos_y_adulto_mayor: .08 },
    "Millennial (28-43)": { solo: .18, pareja_sin_hijos: .18, con_hijos: .40, con_adulto_mayor: .10, hijos_y_adulto_mayor: .14 },
    "Gen X (44-59)": { solo: .12, pareja_sin_hijos: .14, con_hijos: .38, con_adulto_mayor: .14, hijos_y_adulto_mayor: .22 },
    "Boomer (60+)": { solo: .20, pareja_sin_hijos: .32, con_hijos: .14, con_adulto_mayor: .22, hijos_y_adulto_mayor: .12 }
  };
  var EDU_BY_NSE = {
    A: { alta: .65, media: .30, baja: .05 },
    B: { alta: .42, media: .43, baja: .15 },
    C: { alta: .22, media: .46, baja: .32 },
    D: { alta: .10, media: .35, baja: .55 },
    E: { alta: .04, media: .20, baja: .76 }
  };
  var SESGO_BY_NSE = {
    A: { alto: .25, medio: .35, bajo: .40 },
    B: { alto: .32, medio: .38, bajo: .30 },
    C: { alto: .41, medio: .37, bajo: .22 },
    D: { alto: .48, medio: .35, bajo: .17 },
    E: { alto: .52, medio: .33, bajo: .15 }
  };
  var CANAL_BY_GEN = {
    "Gen Z (18-27)": { "Directo/Digital": .50, "Bancaseguros": .25, "Broker": .15, "Ninguno": .10 },
    "Millennial (28-43)": { "Directo/Digital": .42, "Bancaseguros": .30, "Broker": .20, "Ninguno": .08 },
    "Gen X (44-59)": { "Directo/Digital": .28, "Bancaseguros": .32, "Broker": .30, "Ninguno": .10 },
    "Boomer (60+)": { "Directo/Digital": .18, "Bancaseguros": .30, "Broker": .38, "Ninguno": .14 }
  };
  var EXP_BY_NSE = {
    A: { ninguna: .28, positiva: .42, negativa_propia_o_cercana: .30 },
    B: { ninguna: .36, positiva: .32, negativa_propia_o_cercana: .32 },
    C: { ninguna: .46, positiva: .20, negativa_propia_o_cercana: .34 },
    D: { ninguna: .55, positiva: .12, negativa_propia_o_cercana: .33 },
    E: { ninguna: .62, positiva: .08, negativa_propia_o_cercana: .30 }
  };
  var EXPO = {
    "Lima Metro": { alta: .85, media: .13, baja: .02 },
    "Resto Costa": { alta: .70, media: .25, baja: .05 },
    "Sierra": { alta: .40, media: .45, baja: .15 },
    "Selva": { alta: .20, media: .45, baja: .35 }
  };
  var NINO = {
    "Lima Metro": { alta: .45, media: .38, baja: .17 },
    "Resto Costa": { alta: .78, media: .17, baja: .05 },
    "Sierra": { alta: .50, media: .35, baja: .15 },
    "Selva": { alta: .75, media: .20, baja: .05 }
  };
  var APERTURA = {
    "Gen Z (18-27)": { alta: .55, media: .32, baja: .13 },
    "Millennial (28-43)": { alta: .45, media: .35, baja: .20 },
    "Gen X (44-59)": { alta: .32, media: .40, baja: .28 },
    "Boomer (60+)": { alta: .22, media: .40, baja: .38 }
  };
  var CRONICA_P = { "Gen Z (18-27)": .24, "Millennial (28-43)": .38, "Gen X (44-59)": .58, "Boomer (60+)": .80 };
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
  var FORMAL_REG = { "Lima Metro": 1.15, "Resto Costa": 1.0, "Sierra": .85, "Selva": .80 };
  var PREVISION = {
    formal_dependiente: { AFP: .60, ONP: .30, ninguna: .10 },
    independiente_microemprendedor: { AFP: .25, ONP: .10, ninguna: .65 },
    informal: { AFP: .10, ONP: .05, ninguna: .85 }
  };
  var VEHICULO = {
    "Lima Metro": { ninguno: .55, auto: .30, moto_mototaxi: .15 },
    "Resto Costa": { ninguno: .50, auto: .18, moto_mototaxi: .32 },
    "Sierra": { ninguno: .55, auto: .12, moto_mototaxi: .33 },
    "Selva": { ninguno: .40, auto: .10, moto_mototaxi: .50 }
  };
  var VEH_NSE = {
    A: { ninguno: .30, auto: 3.50, moto_mototaxi: .25 },
    B: { ninguno: .60, auto: 2.40, moto_mototaxi: .55 },
    C: { ninguno: .95, auto: 1.15, moto_mototaxi: 1.00 },
    D: { ninguno: 1.15, auto: .40, moto_mototaxi: 1.25 },
    E: { ninguno: 1.30, auto: .15, moto_mototaxi: 1.20 }
  };
  var DISP_DATOS = {
    alta: {
      confia: { alta: .45, media: .35, baja: .20 },
      neutral: { alta: .30, media: .40, baja: .30 },
      desconfia: { alta: .10, media: .30, baja: .60 }
    },
    media: {
      confia: { alta: .25, media: .40, baja: .35 },
      neutral: { alta: .15, media: .35, baja: .50 },
      desconfia: { alta: .05, media: .20, baja: .75 }
    },
    baja: {
      confia: { alta: .10, media: .25, baja: .65 },
      neutral: { alta: .05, media: .15, baja: .80 },
      desconfia: { alta: .02, media: .08, baja: .90 }
    }
  };
  var DRV = {
    nse: { A: 1.6, B: 1.0, C: 0.2, D: -0.4, E: -0.9 },
    edu: { alta: 0.9, media: 0.2, baja: -0.5 },
    sesgo: { alto: -0.7, medio: -0.1, bajo: 0.5 },
    conf: { confia: 0.6, neutral: 0.0, desconfia: -0.5 },
    lab: { formal_dependiente: 0.5, independiente_microemprendedor: 0.1, informal: -0.5 },
    banc: { true: 0.4, false: -0.2 },
    veh: { auto: 0.5, moto_mototaxi: -0.1, ninguno: 0.0 },
    prev: { AFP: 0.2, ONP: 0.0, ninguna: -0.2 },
    intercepto: -0.05
  };
  var P_VOL = { A: .75, B: .60, C: .40, D: .25, E: .15 };

  function normPick(rng, obj) {
    var tot = 0, out = {}, ks = Object.keys(obj);
    for (var i = 0; i < ks.length; i++) tot += obj[ks[i]];
    for (var j = 0; j < ks.length; j++) out[ks[j]] = obj[ks[j]] / (tot || 1);
    return pick(rng, out);
  }

  function makeUser(rng, idx) {
    var region = pick(rng, M.region);
    var generacion = pick(rng, GEN_BY_REG[region]);
    var edad = sampleEdad(rng, generacion);
    var genero = pick(rng, M.genero);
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

    var labD = {
      formal_dependiente: Math.max(.02, LABORAL[nse].formal_dependiente * FORMAL_REG[region]),
      independiente_microemprendedor: LABORAL[nse].independiente_microemprendedor,
      informal: LABORAL[nse].informal
    };
    var laboral = normPick(rng, labD);
    var prevision = pick(rng, PREVISION[laboral]);

    var vehD = {
      ninguno: VEHICULO[region].ninguno * VEH_NSE[nse].ninguno,
      auto: VEHICULO[region].auto * VEH_NSE[nse].auto,
      moto_mototaxi: VEHICULO[region].moto_mototaxi * VEH_NSE[nse].moto_mototaxi
    };
    var vehiculo = normPick(rng, vehD);

    var sAcc = -0.1
      + ({ "Lima Metro": 1.0, "Resto Costa": 0.4, "Sierra": -0.2, "Selva": -0.6 })[region]
      + ({ A: 1.2, B: 0.8, C: 0.2, D: -0.4, E: -0.8 })[nse]
      + ({ "Gen Z (18-27)": 0.8, "Millennial (28-43)": 0.5, "Gen X (44-59)": 0.0, "Boomer (60+)": -0.6 })[generacion]
      + (genero === "mujer" ? -0.08 : 0.08);
    var acceso = orderedLogit(rng, sAcc, 0.7, -0.4, 0.65);

    var sBanc = 0.48
      + ({ A: 2.0, B: 1.3, C: 0.4, D: -0.3, E: -0.9 })[nse]
      + ({ "Lima Metro": 0.5, "Resto Costa": 0.1, "Sierra": -0.2, "Selva": -0.3 })[region]
      + ({ alta: 0.8, media: 0.1, baja: -0.7 })[acceso]
      + (genero === "mujer" ? -0.06 : 0.06);
    var bancarizado = rng() < sigmoid(sBanc);

    var sPlat = -3.15
      + ({ informal: 0.6, independiente_microemprendedor: 0.8, formal_dependiente: -1.5 })[laboral]
      + ({ "Gen Z (18-27)": 0.8, "Millennial (28-43)": 0.5, "Gen X (44-59)": -0.4, "Boomer (60+)": -1.5 })[generacion]
      + ({ alta: 0.6, media: 0.0, baja: -1.0 })[acceso];
    var plataforma = rng() < sigmoid(sPlat);

    // confianza (canal + experiencia_siniestro + educacion + nse)
    var shift = ({ "Broker": .14, "Directo/Digital": -.03, "Bancaseguros": 0, "Ninguno": -.04 })[canal]
      + ({ positiva: .22, ninguna: .02, negativa_propia_o_cercana: -.20 })[expSiniestro]
      + ({ alta: .06, media: .01, baja: -.03 })[edu]
      + ({ A: .06, B: .03, C: 0, D: -.02, E: -.03 })[nse];
    var cd = {
      desconfia: Math.max(.02, Math.min(.88, .48 - shift)),
      neutral: .29,
      confia: Math.max(.02, Math.min(.85, .23 + shift))
    };
    var confianza = normPick(rng, cd);
    var disposicionDatos = pick(rng, DISP_DATOS[apertura][confianza]);

    // tenencia
    var score = DRV.intercepto + DRV.nse[nse] + DRV.edu[edu] + DRV.sesgo[sesgo] + DRV.conf[confianza]
      + DRV.lab[laboral] + DRV.banc[bancarizado ? "true" : "false"] + DRV.veh[vehiculo] + DRV.prev[prevision];
    var tenencia;
    if (rng() >= sigmoid(score)) tenencia = "ninguno";
    else {
      var pv = P_VOL[nse];
      if (laboral === "formal_dependiente") pv *= 0.7;
      if (vehiculo === "auto") pv *= 0.85;
      tenencia = (rng() < pv) ? "voluntario" : "obligatorio";
    }

    // seguro desastres
    var base = .033 * 0.85, mult = 1;
    mult *= ({ A: 4, B: 2.5, C: 1, D: .4, E: .2 })[nse];
    mult *= ({ alta: 1.4, media: 1, baja: .6 })[exposicion];
    mult *= ({ alta: 1.15, media: 1, baja: .85 })[nino];
    mult *= ({ voluntario: 3, obligatorio: .8, ninguno: .1 })[tenencia];
    mult *= ({ propietario_formal: 1.6, propietario_informal: .5, alquila: .45, cedida: .35 })[vivienda];
    var desastres = rng() < Math.min(.95, base * mult);

    // WTP
    var tieneDep = hogar === "con_hijos" || hogar === "con_adulto_mayor" || hogar === "hijos_y_adulto_mayor";
    var meanWtp = (tenencia === "ninguno" ? .66 : 1.05) + (cronica ? .08 : 0) + (tieneDep ? .05 : 0);
    var wtp = gauss(rng, meanWtp, tenencia === "ninguno" ? .18 : .20);
    wtp = Math.max(0, Math.round(wtp * 1000) / 1000);

    var sMic = -0.1
      + ({ A: -0.3, B: 0.0, C: 0.5, D: 0.4, E: -0.2 })[nse]
      + ({ informal: 0.5, independiente_microemprendedor: 0.4, formal_dependiente: -0.2 })[laboral]
      + ({ alta: 0.5, media: 0.1, baja: -0.5 })[acceso]
      + (plataforma ? 0.6 : 0.0)
      + ({ alto: -0.4, medio: 0.0, bajo: 0.3 })[sesgo];
    var microseguro = orderedLogit(rng, sMic, 0.85, -0.45, 0.6);

    // Respuestas probabilísticas pre-muestreadas para reglas heurísticas (consistencia en desgloses)
    var qContratar = tenencia === "voluntario" ? "si" : orderedLogit(
      rng,
      ({ confia: 2, neutral: 0, desconfia: -1.5 })[confianza]
        + ({ A: 1.5, B: 1.5, C: 0.3, D: -0.5, E: -1 })[nse]
        + ({ alto: -1.2, medio: -0.3, bajo: 0.5 })[sesgo]
        + ({ alta: 0.8, media: 0.2, baja: -0.4 })[edu]
        + (tieneDep ? 0.3 : 0),
      1.5, -0.6, 0.75, ["si", "condiciones", "no"]
    );
    var qMarca = orderedLogit(
      rng,
      ({ confia: 2, neutral: 0, desconfia: -2 })[confianza]
        + ({ voluntario: 1, obligatorio: 0, ninguno: -0.5 })[tenencia]
        + ({ "Broker": 1, "Bancaseguros": 0.7, "Directo/Digital": -0.3, "Ninguno": -0.5 })[canal]
        + ({ positiva: 0.8, ninguna: 0.0, negativa_propia_o_cercana: -1.0 })[expSiniestro],
      1.5, -0.6, 0.8, ["positiva", "neutral", "critica"]
    );

    return {
      id: "u" + idx, generacion: generacion, edad: edad, genero: genero, nse: nse, region: region,
      composicion_hogar: hogar, educacion: edu, sesgo: sesgo, canal: canal,
      experiencia_siniestro: expSiniestro, situacion_laboral: laboral,
      cobertura_previsional: prevision, tenencia_vehiculo: vehiculo, tenencia_vivienda: vivienda,
      acceso_digital: acceso, bancarizado: bancarizado, trabajo_plataforma_digital: plataforma,
      enfermedad_cronica: cronica, exposicion: exposicion, exposicion_inundacion_nino: nino,
      apertura: apertura, confianza: confianza, disposicion_datos: disposicionDatos,
      tenencia: tenencia, desastres: desastres, wtp: wtp, propension_microseguro: microseguro,
      _q_contratar: qContratar, _q_marca: qMarca
    };
  }

  function generate(n, seed) {
    var rng = mulberry32(seed | 0), out = [];
    for (var i = 0; i < n; i++) out.push(makeUser(rng, i));
    return out;
  }

  // ---- Preguntas (con etiqueta de origen: variable_calibrada vs regla_heuristica) ----
  var QUESTIONS = {
    confianza: {
      label: "¿Confías en las aseguradoras?",
      origen: "variable_calibrada",
      cats: [
        { key: "confia", label: "Confío", color: C.green },
        { key: "neutral", label: "Neutral", color: C.gray },
        { key: "desconfia", label: "Desconfío", color: C.red }
      ],
      favorable: "confia",
      answer: function (u) { return u.confianza; },
      lens: "La confianza sube con corredor y buena experiencia previa, pero cae fuerte ante un mal siniestro propio o de un familiar (SBS 2023: 47% cita incumplimiento del servicio).",
      reco: "Priorizar cumplimiento verificable en siniestros, lenguaje claro en coberturas y soporte del canal corredor en segmentos escépticos."
    },
    contratar: {
      label: "¿Contratarías un seguro hoy?",
      origen: "regla_heuristica",
      cats: [
        { key: "si", label: "Sí", color: C.green },
        { key: "condiciones", label: "Sí, con condiciones", color: C.amber },
        { key: "no", label: "No", color: C.red }
      ],
      favorable: "si",
      answer: function (u) { return u._q_contratar; },
      lens: "Regla heurística probabilística: el cortoplacismo y el precio frenan la compra en NSE bajos; tener dependientes, confianza y educación financiera la impulsan.",
      reco: "Activar a los “indecisos con condiciones” con precio claro, pagos flexibles y pruebas de siniestros pagados a tiempo."
    },
    tenencia: {
      label: "¿Tienes algún seguro actualmente?",
      origen: "variable_calibrada",
      cats: [
        { key: "voluntario", label: "Seguro voluntario", color: C.green },
        { key: "obligatorio", label: "Solo obligatorio", color: C.teal },
        { key: "ninguno", label: "Ninguno", color: C.gray }
      ],
      favorable: "voluntario",
      answer: function (u) { return u.tenencia; },
      lens: "Cerca de 4 de cada 10 peruanos tiene o tuvo seguro; la tenencia voluntaria se concentra en NSE altos, Lima y personas con empleo formal.",
      reco: "Diseñar productos de entrada (microseguros) para convertir a quienes hoy solo tienen cobertura obligatoria o ninguna."
    },
    marca: {
      label: "¿Qué piensas de {brand}?",
      needsBrand: true,
      origen: "regla_heuristica",
      cats: [
        { key: "positiva", label: "Positiva", color: C.green },
        { key: "neutral", label: "Neutral / evalúa", color: C.amber },
        { key: "critica", label: "Crítica", color: C.red }
      ],
      favorable: "positiva",
      answer: function (u) { return u._q_marca; },
      lens: "Regla heurística probabilística: el reconocimiento de marca rara vez se traduce en confianza automática; la experiencia previa en siniestros mueve la aguja.",
      reco: "Convertir el reconocimiento en confianza con garantías de servicio (tiempos de pago) y reforzar la atención en provincias."
    },
    datos_ia: {
      label: "¿Compartirías tus datos de conducta con una aseguradora para pricing con IA?",
      origen: "variable_calibrada",
      cats: [
        { key: "alta", label: "Sí, sin problema", color: C.green },
        { key: "media", label: "Con reservas", color: C.amber },
        { key: "baja", label: "No", color: C.red }
      ],
      favorable: "alta",
      answer: function (u) { return u.disposicion_datos; },
      lens: "Confiar en la IA en abstracto no implica compartir datos reales: la disposición conductual cae fuerte cuando hay desconfianza en la aseguradora.",
      reco: "Construir primero transparencia verificable en siniestros y ofrecer beneficios tangibles y reversibles al pedir datos de conducta."
    },
    microseguro: {
      label: "¿Contratarías un microseguro de S/ 5–15 al mes?",
      origen: "variable_calibrada",
      cats: [
        { key: "alta", label: "Alta propensión", color: C.green },
        { key: "media", label: "Propensión media", color: C.amber },
        { key: "baja", label: "Baja propensión", color: C.red }
      ],
      favorable: "alta",
      answer: function (u) { return u.propension_microseguro; },
      lens: "La propensión a microseguros corre en paralelo a la tenencia tradicional: despega en NSE C/D, trabajadores independientes/de plataformas y alto acceso digital.",
      reco: "Distribuir vía billeteras digitales y apps de trabajo con suscripción sin trámites y cobertura inmediata de accidentes o salud ambulatoria."
    }
  };

  function applyFilters(users, f) {
    f = f || {};
    return users.filter(function (u) {
      return (!f.nse || !f.nse.length || f.nse.indexOf(u.nse) >= 0)
        && (!f.generacion || !f.generacion.length || f.generacion.indexOf(u.generacion) >= 0)
        && (!f.region || !f.region.length || f.region.indexOf(u.region) >= 0)
        && (!f.canal || !f.canal.length || f.canal.indexOf(u.canal) >= 0);
    });
  }

  function tally(users, q, brand) {
    var counts = {}; q.cats.forEach(function (c) { counts[c.key] = 0; });
    users.forEach(function (u) { counts[q.answer(u, brand)]++; });
    var n = users.length || 1;
    return q.cats.map(function (c) {
      return { key: c.key, label: c.label, color: c.color, value: counts[c.key], pct: Math.round(1000 * counts[c.key] / n) / 10 };
    });
  }

  var DIM = { nse: ["A", "B", "C", "D", "E"], generacion: Object.keys(M.generacion), region: Object.keys(M.region), canal: Object.keys(M.canal) };
  function dimKey(dim) { return dim; }

  function breakdown(users, q, dim, brand) {
    var field = dimKey(dim);
    var levels = DIM[dim];
    return levels.map(function (lv) {
      var sub = users.filter(function (u) { return u[field] === lv; });
      var t = tally(sub, q, brand);
      return { level: lv, n: sub.length, cats: t };
    }).filter(function (r) { return r.n > 0; });
  }

  function favPct(users, q, brand) {
    if (!users.length) return 0;
    var f = 0; users.forEach(function (u) { if (q.answer(u, brand) === q.favorable) f++; });
    return Math.round(1000 * f / users.length) / 10;
  }

  function insights(users, q, brand, filtersDesc) {
    var n = users.length;
    var t = tally(users, q, brand).slice().sort(function (a, b) { return b.value - a.value; });
    var dom = t[0];
    var favLabel = q.cats.filter(function (c) { return c.key === q.favorable; })[0].label;
    var fp = favPct(users, q, brand);

    var byNse = DIM.nse.map(function (lv) {
      var sub = users.filter(function (u) { return u.nse === lv; });
      return { lv: lv, n: sub.length, fp: favPct(sub, q, brand) };
    }).filter(function (r) { return r.n >= Math.max(3, n * 0.02); });
    byNse.sort(function (a, b) { return b.fp - a.fp; });

    var byGen = DIM.generacion.map(function (lv) {
      var sub = users.filter(function (u) { return u.generacion === lv; });
      return { lv: lv, n: sub.length, fp: favPct(sub, q, brand) };
    }).filter(function (r) { return r.n >= Math.max(3, n * 0.02); });
    byGen.sort(function (a, b) { return b.fp - a.fp; });

    var label = q.label.replace("{brand}", brand || "la marca");
    var headline = "Sobre “" + label + "”, la postura predominante es “" + dom.label +
      "” con " + dom.pct + "% de las " + n + " respuestas" + (filtersDesc ? " (" + filtersDesc + ")" : "") + ".";

    var bullets = [];
    bullets.push("Respuesta favorable (“" + favLabel + "”): " + fp + "% del grupo.");
    if (byNse.length >= 2) {
      var bestN = byNse[0], worstN = byNse[byNse.length - 1];
      bullets.push("Por nivel socioeconómico, el NSE " + bestN.lv + " es el más favorable (" + bestN.fp +
        "% “" + favLabel + "”) frente al NSE " + worstN.lv + " (" + worstN.fp + "%).");
    }
    if (byGen.length >= 2 && Math.abs(byGen[0].fp - byGen[byGen.length - 1].fp) >= 8) {
      var bestG = byGen[0], worstG = byGen[byGen.length - 1];
      bullets.push("Brecha generacional: " + bestG.lv + " lidera (" + bestG.fp + "%) y " +
        worstG.lv + " es el más bajo (" + worstG.fp + "%).");
    }
    var avgWtp = users.reduce(function (s, u) { return s + u.wtp; }, 0) / (n || 1);
    bullets.push("Disposición a pagar promedio: " + (Math.round(avgWtp * 100) / 100) +
      "× del precio justo (1.0 = precio técnico del riesgo).");
    bullets.push(q.lens);

    return { headline: headline, bullets: bullets, recommendation: q.reco, dominant: dom, favPct: fp };
  }

  var api = {
    palette: C, M: M, DIM: DIM, QUESTIONS: QUESTIONS,
    generate: generate, applyFilters: applyFilters, tally: tally,
    breakdown: breakdown, insights: insights, favPct: favPct
  };

  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.SynthEngine = api;
})(typeof window !== "undefined" ? window : globalThis);
