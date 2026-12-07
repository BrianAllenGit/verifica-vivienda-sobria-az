#!/usr/bin/env python3
"""Builds index.html (Spanish and English in one static page) from the data below.
Every phone number and link here is checked by tools/verify_facts.py against saved captures of the official pages."""
import html, json, os

SITE_URL = "https://camino.earth/verifica-vivienda-sobria-az/"
CHECKED = "2026-11-28"
CHECKED_ES = "28 de noviembre de 2026"
CHECKED_EN = "November 28, 2026"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape

# ---- Eviction help written in our own words. Every fact below was read on EV_CHECKED on the primary pages named in EV_SRC.
EV_CHECKED = "2026-12-06"
EV_CHECKED_TXT = {"es": "6 de diciembre de 2026", "en": "December 6, 2026"}
EV_FORMS_URL = "https://www.azcourts.gov/selfservicecenter/Landlord/Tenant-Disputes-Eviction-Actions/Forms-and-Notices"
# (es, en) text only, no links: the people reading this should not be sent to outside sites.
EV_SRC = [
    ("Leyes de Arizona (A.R.S.) 33-1368, 33-1377 y 12-1178, azleg.gov",
     "Arizona Revised Statutes (A.R.S.) 33-1368, 33-1377 and 12-1178, azleg.gov"),
    ("Poder Judicial de Arizona, Centro de Autoservicio: Eviction Actions, Forms and Notices y preguntas frecuentes, azcourts.gov",
     "Arizona Judicial Branch, Self-Service Center: Eviction Actions, Forms and Notices and FAQs, azcourts.gov"),
]
EV = {
 "es": {
  "h": "Si recibes un aviso de desalojo",
  "lead": "No lo ignores. Un aviso todavía no es una orden de la corte, pero los plazos son cortos. Los días se cuentan como días corridos (calendario).",
  "h_notice": "Qué significa tu aviso",
  "notices": [
   "<strong>Aviso de 5 días para pagar la renta.</strong> Tienes 5 días después del aviso por escrito para pagar toda la renta atrasada y el recargo por pago tardío que diga tu contrato escrito. Si pagas a tiempo, sigues con tu contrato.",
   "<strong>Aviso de 10 días por no cumplir el contrato.</strong> Dice qué se supone que hiciste mal. Si lo arreglas dentro de 10 días, el contrato no termina.",
   "<strong>Aviso de 5 días por un problema de salud o seguridad.</strong> Igual, pero tienes 5 días para arreglarlo.",
   "<strong>Segundo aviso por lo mismo.</strong> Si vuelve a pasar algo igual o parecido, el dueño puede ir a la corte 10 días después de avisarte por escrito.",
   "<strong>Aviso de salida inmediata.</strong> Es para faltas graves que no se pueden arreglar, por ejemplo violencia o drogas en la vivienda. No te da tiempo para arreglarlo.",
  ],
  "h_court": "Si el dueño va a la corte",
  "court": [
   "Recibes un citatorio (papel de la corte). La audiencia es entre 3 y 6 días después de la fecha del citatorio, y te lo deben entregar por lo menos 2 días antes. Si te lo pegan en la puerta y también te lo mandan por correo certificado, se considera que lo recibiste 3 días después de enviarlo.",
   "Si el aviso fue de falta grave sin arreglo, la audiencia es a más tardar el tercer día después de que presenten la demanda. Si la corte da la razón al dueño, ordena que salgas entre 12 y 24 horas después.",
   "Si pierdes en la audiencia, la corte no puede dar la orden para sacarte hasta que pasen 5 días corridos después de la sentencia.",
  ],
  "h_do": "Qué hacer ahora",
  "do": [
   "<strong>No lo ignores.</strong> Guarda el aviso y el citatorio. Toma foto de todo.",
   "<strong>Ve a la audiencia, y llega temprano.</strong> Ve a la corte que dice tu citatorio. En una corte de justicia (Justice Court) no tienes que presentar una respuesta por escrito, a menos que el juez te lo pida.",
   "<strong>Si puedes pagar, paga cuanto antes.</strong> Antes de que el dueño vaya a la corte: la renta atrasada y el recargo del contrato. Después de que presente la demanda: también los honorarios del abogado y los costos de la corte. Después de la sentencia: solo si el dueño quiere aceptarlo.",
   "<strong>Pide ayuda legal gratis hoy.</strong> Mira abajo.",
  ],
  "forms": "Formularios para responder a un desalojo (sitio oficial de los tribunales de Arizona)",
  "h_help": "Ayuda legal gratuita",
  "help": "El Poder Judicial de Arizona lista estos programas de ayuda legal gratuita para inquilinos. No son parte de la corte. Llama y pregunta si te pueden ayudar:",
  "help_li": [
   ("Community Legal Services", "condados de Maricopa, Mohave, La Paz, Yavapai y Yuma, San Luis, Apache Junction y Queen Creek", "1-800-852-9075", "+18008529075"),
   ("Southern Arizona Legal Aid", "condados de Apache, Cochise, Gila, Graham, Greenlee, Navajo, Pima, Pinal y Santa Cruz", "1-800-248-6789", "+18002486789"),
   ("DNA People's Legal Services", "condado de Coconino, Nación Navajo y Nación Hopi", "1-800-789-5781", "+18007895781"),
  ],
  "call": "Llamar al",
  "src": "De dónde viene esta información", "chk": "revisado el",
  "note": "Esto es información general, no consejo legal.",
 },
 "en": {
  "h": "If you get an eviction notice",
  "lead": "Do not ignore it. A notice is not yet a court order, but the deadlines are short. Days are counted as calendar days.",
  "h_notice": "What your notice means",
  "notices": [
   "<strong>5-day notice to pay rent.</strong> You have 5 days after the written notice to pay all the past-due rent and the late fee your written lease sets. If you pay in time, you keep your lease.",
   "<strong>10-day notice for breaking the lease.</strong> It says what you supposedly did wrong. If you fix it within 10 days, the lease does not end.",
   "<strong>5-day notice for a health or safety problem.</strong> Same idea, but you have 5 days to fix it.",
   "<strong>Second notice for the same thing.</strong> If something the same or similar happens again, the landlord can go to court 10 days after giving you a written notice.",
   "<strong>Immediate notice to move out.</strong> This is for serious problems that cannot be fixed, such as violence or drugs at the home. It gives you no time to fix it.",
  ],
  "h_court": "If the landlord goes to court",
  "court": [
   "You get a summons (a court paper). The hearing is 3 to 6 days after the date of the summons, and it must be served at least 2 days before. If it is posted on your door and also mailed by certified mail, you are treated as having received it 3 days after it is mailed.",
   "If the notice was for a serious breach with no chance to fix it, the hearing is no later than the third day after the case is filed. If the court sides with the landlord, it orders you out 12 to 24 hours later.",
   "If you lose at the hearing, the court cannot issue the order to remove you until 5 calendar days after the judgment.",
  ],
  "h_do": "What to do now",
  "do": [
   "<strong>Do not ignore it.</strong> Keep the notice and the summons. Take photos of everything.",
   "<strong>Go to the hearing, and arrive early.</strong> Go to the court named on your summons. In Justice Court you do not have to file a written answer unless the judge tells you to.",
   "<strong>If you can pay, pay as soon as you can.</strong> Before the landlord goes to court: the past-due rent and the late fee in the lease. After the case is filed: also the attorney fees and court costs. After a judgment: only if the landlord chooses to accept it.",
   "<strong>Ask for free legal help today.</strong> See below.",
  ],
  "forms": "Forms to answer an eviction (official Arizona courts site)",
  "h_help": "Free legal help",
  "help": "The Arizona Judicial Branch lists these free legal help programs for tenants. They are not part of the court. Call and ask if they can help you:",
  "help_li": [
   ("Community Legal Services", "Maricopa, Mohave, La Paz, Yavapai and Yuma counties, San Luis, Apache Junction and Queen Creek", "1-800-852-9075", "+18008529075"),
   ("Southern Arizona Legal Aid", "Apache, Cochise, Gila, Graham, Greenlee, Navajo, Pima, Pinal and Santa Cruz counties", "1-800-248-6789", "+18002486789"),
   ("DNA People's Legal Services", "Coconino County, Navajo Nation and Hopi Nation", "1-800-789-5781", "+18007895781"),
  ],
  "call": "Call",
  "src": "Where this information comes from", "chk": "checked on",
  "note": "This is general information, not legal advice.",
 },
}


def evict_body(lang, hlevel="h3"):
    """Inner HTML of the eviction help section (no wrapper, no top heading)."""
    t = EV[lang]
    esc = html.escape
    ul = lambda items: '<ul class="list">%s</ul>' % "".join("<li>%s</li>" % x for x in items)
    help_ul = '<ul class="list">%s</ul>' % "".join(
        '<li><strong>%s</strong> (%s). <a class="btn call" href="tel:%s">%s %s</a></li>' % (esc(n), esc(w), tel_, t["call"], num)
        for n, w, num, tel_ in t["help_li"])
    src_li = "".join("<li>%s</li>" % esc(s[0 if lang == "es" else 1]) for s in EV_SRC)
    return (
        '<p><strong>%s</strong></p><%s>%s</%s>%s<%s>%s</%s>%s<%s>%s</%s>%s'
        '<div class="calls"><a class="btn secondary" href="%s" rel="noopener noreferrer"%s>%s</a></div>'
        '<%s>%s</%s><p>%s</p>%s<p class="hint">%s</p>'
        '<div class="src"><%s>%s</%s><ul>%s</ul><p class="chk">(%s <time datetime="%s">%s</time>)</p></div>'
    ) % (
        t["lead"], hlevel, t["h_notice"], hlevel, ul(t["notices"]),
        hlevel, t["h_court"], hlevel, ul(t["court"]),
        hlevel, t["h_do"], hlevel, ul(t["do"]),
        EV_FORMS_URL, ' lang="en"' if lang == "es" else "", esc(t["forms"]),
        hlevel, t["h_help"], hlevel, t["help"], help_ul, t["note"],
        hlevel, t["src"], hlevel, src_li, t["chk"], EV_CHECKED, EV_CHECKED_TXT[lang],
    )


TITLE = {"es": "Verifica tu vivienda sobria antes de mudarte (Arizona)",
         "en": "Check a sober living home before you move in (Arizona)"}
DESC = {"es": "Señales de alarma, cómo revisar la licencia en AZ Care Check y AHCCCS, y números oficiales para pedir ayuda. Arizona, español e inglés. Sin rastreo.",
        "en": "Red flags, how to check a license on AZ Care Check and AHCCCS, and official numbers for help. Arizona, Spanish and English. No tracking."}

# key -> (url, es label, en label)
SRC = {
 "sl":   ("https://azahcccs.gov/soberlivingfraud", "AHCCCS: Respuesta al fraude en viviendas sobrias (inglés)", "AHCCCS: Sober Living Fraud Response"),
 "four": ("https://azahcccs.gov/Fraud/Downloads/4StepsToReviewProviderCredibility.pdf", "AHCCCS: 4 pasos para revisar a un proveedor, hoja informativa PDF, revisada el 21 de agosto de 2023 (inglés)", "AHCCCS: 4 Steps to Review Provider Credibility, flier (PDF), revised August 21, 2023"),
 "tr":   ("https://azahcccs.gov/TribalResources", "AHCCCS: Recursos para miembros tribales (inglés)", "AHCCCS: Tribal Resources"),
 "rf":   ("https://azahcccs.gov/Fraud/ReportFraud/", "AHCCCS: Reportar fraude, desperdicio y abuso (inglés)", "AHCCCS: Report Fraud, Waste, and Abuse"),
 "susp": ("https://azahcccs.gov/Fraud/Providers/actions.html", "AHCCCS: Suspensiones y terminaciones de proveedores (inglés)", "AHCCCS: Provider Suspensions and Terminations"),
 "dir":  ("https://ahcccsproviderdirectory.az-apep.gov/OPD", "AHCCCS: Directorio en línea de proveedores", "AHCCCS: Online Provider Directory"),
 "dirp": ("https://azahcccs.gov/Members/ProgramsAndCoveredServices/ProviderListings/", "AHCCCS: Página del directorio de proveedores (inglés)", "AHCCCS: Online Provider Directory page"),
 "cc":   ("https://azcarecheck.azdhs.gov/s/", "ADHS: AZ Care Check (inglés)", "ADHS: AZ Care Check"),
 "bbhl": ("https://www.azdhs.gov/licensing/bbhl-facilities/index.php", "ADHS: Oficina de licencias de centros de salud conductual (inglés)", "ADHS: Bureau of Behavioral Health Facilities Licensing"),
 "adhsf":("https://app3.azdhs.gov/PROD-AZHSComplaint-UI", "ADHS: Formulario de queja en línea (inglés)", "ADHS: Online Complaint Form"),
 "form": ("https://servicenow.azahcccs.gov/gsp?id=sc_cat_item_gsp_fraud&sys_id=2a04db39db9d76501029f055f396195e", "AHCCCS: Formulario en línea para reportar fraude (inglés)", "AHCCCS: online form to report fraud"),
 "mfcu": ("https://www.azag.gov/complaints/mfcu", "Procuraduría General de Arizona: Queja a la Unidad de Control de Fraude de Medicaid (inglés)", "Arizona Attorney General: Medicaid Fraud Control Unit complaint form"),
 "sam":  ("https://www.samhsa.gov/find-help/helplines", "SAMHSA: Líneas de ayuda de salud mental y uso de sustancias (inglés)", "SAMHSA: Mental Health and Substance Use Helplines"),
 "ft":   ("https://findtreatment.gov/", "FindTreatment.gov (SAMHSA)", "FindTreatment.gov (SAMHSA)"),
}

def a(key, lang, label=None, cls=None):
    u, es, en = SRC[key]
    lab = label or (es if lang == "es" else en)
    lg = ' lang="en"' if (lang == "es" and "(inglés)" in lab) else ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{e(u)}" rel="noopener noreferrer"{lg}>{e(lab)}</a>'

def src_block(keys, lang):
    t = "De dónde viene esta información" if lang == "es" else "Where this information comes from"
    chk = f"revisado el <time datetime=\"{CHECKED}\">{CHECKED_ES}</time>" if lang == "es" else f"checked on <time datetime=\"{CHECKED}\">{CHECKED_EN}</time>"
    lis = "".join(f'<li>{a(k, lang)} <span class="chk">({chk})</span></li>' for k in keys)
    return f'<div class="src"><h3>{t}</h3><ul>{lis}</ul></div>'

# ---- red flags: (id, es title, en title, es why, en why, source keys, official?)
FLAGS = [
 ("rent",
  "Te ofrecen renta gratis, vivienda gratis, regalos, dinero, drogas o alcohol",
  "They offer free rent, free housing, gifts, money, drugs or alcohol",
  "AHCCCS, la agencia de Medicaid de Arizona, dice que ofrecer incentivos como regalos, dinero, vivienda, drogas o alcohol para conseguir tu información o meterte a un tratamiento es una señal de alarma. AHCCCS dice que no tengas miedo de pedir ayuda.",
  "AHCCCS, Arizona's Medicaid agency, says offering incentives such as gifts, money, housing, drugs or alcohol to get your information or get you into treatment is a red flag. AHCCCS says not to be afraid to reach out for help.",
  ["tr"], True),
 ("ride",
  "Te ofrecen un viaje o transporte gratis para llegar",
  "They offer a free ride or trip to get you there",
  "AHCCCS incluye en su lista de señales de alarma a quien ofrece incentivos para meterte a un vehículo. Cuando los proveedores fraudulentos dejaron de cumplir, el estado tuvo que ayudar a gente varada: AHCCCS informa 125 traslados fuera del estado desde mayo de 2023 (cifra al 30 de septiembre de 2024).",
  "AHCCCS lists it as a red flag when someone offers incentives to get you into a vehicle. When fraudulent providers failed people, the state had to help people left stranded: AHCCCS reports 125 out-of-state transports since May 2023 (figure as of September 30, 2024).",
  ["tr", "sl"], True),
 ("pay",
  "Alguien te paga por inscribirte o por llevar a otras personas",
  "Someone pays you to enroll, or to bring other people",
  "Pagar o cobrar comisiones por pacientes es parte del esquema. AHCCCS enumera «pagar y/o recibir sobornos» (kickbacks) como fraude de proveedores, y su página de fraude en viviendas sobrias enlaza noticias de acusaciones de la Procuraduría General por «patient brokering» (corretaje de pacientes).",
  "Paying or collecting fees for patients is part of the scheme. AHCCCS lists \"paying for and/or receiving kickbacks\" as provider fraud, and its sober living fraud page links Attorney General news about indictments for patient brokering.",
  ["rf", "sl"], True),
 ("id",
  "Te piden tu número de AHCCCS o que cambies o actualices tu plan de salud",
  "They ask for your AHCCCS ID, or to change or update your health plan",
  "AHCCCS lista «te pide que cambies o actualices tu plan de salud» como señal de alarma, y también los incentivos para conseguir tu información. Además, una casa de vida sobria verdadera no es elegible para pagos de AHCCCS ni de seguros (hoja informativa de AHCCCS), así que una «casa sobria» que quiere tu número de AHCCCS merece que te detengas y revises.",
  "AHCCCS lists \"asks you to change or update your health plan\" as a red flag, and also incentives used to get your information. Also, a real sober living home is not eligible for payment from AHCCCS or insurance (AHCCCS flier), so a \"sober home\" that wants your AHCCCS ID is a reason to stop and check.",
  ["tr", "four"], True),
 ("move",
  "Te mueven de una casa a otra, o de un programa a otro, sin que lo pidas",
  "You get moved between homes or programs when you did not ask for it",
  "Esta señal es nuestra: no la encontramos en ninguna lista oficial que pudimos leer. Encaja con lo que describen las fuentes oficiales (reclutadores que te llevan en un vehículo, proveedores que facturan a tu nombre), así que úsala como razón para hacer preguntas y anotar fechas y direcciones, no como prueba.",
  "This flag is ours: we did not find it on any official list we could read. It fits what the official sources describe (recruiters getting you into a vehicle, providers billing in your name), so use it as a reason to ask questions and write down dates and addresses, not as proof.",
  ["tr"], False),
 ("lic",
  "No tiene licencia de ADHS, o no puedes comprobar que la tiene",
  "It has no ADHS license, or you cannot confirm it has one",
  "El Departamento de Servicios de Salud de Arizona (ADHS) da licencia a las casas de vida sobria. Pero la hoja informativa de AHCCCS aclara que la ley no prohíbe que un lugar sin licencia use el nombre «sober living home». Un lugar con consejería o servicios médicos dentro no es una casa sobria: necesita otra licencia. Revisa abajo, en la sección 2.",
  "The Arizona Department of Health Services (ADHS) licenses sober living homes. But the AHCCCS flier says the law does not stop an unlicensed place from using the name \"sober living home\". A place that gives counseling or medical services onsite is not a sober living home: it needs a different license. Check below, in section 2.",
  ["bbhl", "four"], True),
]

MORE = {
 "es": ["Te presionan para decidir en el momento.",
        "Te piden efectivo o pago directo. AHCCCS dice que los proveedores deben facturar a AHCCCS directamente por los servicios cubiertos.",
        "Te quitan tus beneficios de SNAP (estampillas de comida).",
        "Te piden que robes dinero.",
        "Te contactan por tus redes sociales personales.",
        "En el lugar se usa alcohol o drogas abiertamente, o el encargado las da. La hoja informativa de AHCCCS dice que eso no es una casa de vida sobria."],
 "en": ["They pressure you to decide on the spot.",
        "They ask you for cash or payment directly. AHCCCS says providers should bill AHCCCS directly for covered services.",
        "They take your SNAP food benefits.",
        "They ask you to steal money.",
        "They contact you on your personal social media.",
        "People openly use alcohol or drugs there, or the manager provides them. The AHCCCS flier says that is not a sober living home."],
}

def tel(num):  # visible text -> tel: link
    return "tel:+1" + "".join(ch for ch in num if ch.isdigit())[-10:]

def build_lang(lang):
    es = lang == "es"
    L = lambda s_es, s_en: s_es if es else s_en
    p = lang  # id prefix
    out = []
    out.append(f'<div class="{lang} wrap"' + ('' if es else ' lang="en"') + '>')
    out.append(f'<p class="lead">{L("Antes de mudarte a una casa de vida sobria o de aceptar un tratamiento, revisa estas señales y comprueba la licencia. Todo viene de fuentes oficiales de Arizona.", "Before you move into a sober living home or accept a treatment offer, check these warning signs and confirm the license. Everything comes from official Arizona sources.")}</p>')
    out.append(f'<section class="notice" aria-labelledby="{p}-imp-h"><h2 id="{p}-imp-h">{L("Importante", "Important")}</h2><p>{L("Si estás en peligro, llama al 911. Si estás en crisis, llama o manda un texto al 988. Esta página no es consejo legal ni médico: te lleva a fuentes oficiales. No recoge ningún dato tuyo. Los enlaces te llevan a otros sitios.", "If you are in danger, call 911. If you are in crisis, call or text 988. This page is not legal or medical advice: it takes you to official sources. It collects no data about you. Links take you to other sites.")}</p></section>')
    out.append(f'<nav class="jump no-print" aria-label="{L("Ir a una sección", "Jump to a section")}"><h2>{L("¿Qué necesitas?", "What do you need?")}</h2><ul>'
               f'<li><a class="btn secondary" href="#{p}-flags">{L("Señales de alarma", "Red flags")}</a></li>'
               f'<li><a class="btn secondary" href="#{p}-check">{L("Revisar una licencia", "Check a license")}</a></li>'
               f'<li><a class="btn secondary" href="#{p}-help">{L("Números y ayuda oficial", "Official numbers and help")}</a></li>'
               f'<li><a class="btn secondary" href="#{p}-tribal">{L("Para comunidades tribales", "For tribal communities")}</a></li></ul></nav>')

    # 1 flags
    s = [f'<section class="panel card" id="{p}-flags" tabindex="-1" aria-labelledby="{p}-flags-h"><h2 id="{p}-flags-h">1. {L("Señales de alarma", "Red flags")}</h2>',
         f'<p>{L("Una señal no prueba que sea una estafa. Es una razón para parar, preguntar y revisar la licencia antes de firmar o mudarte.", "A flag does not prove a scam. It is a reason to stop, ask questions and check the license before you sign or move in.")}</p>',
         '<ul class="flags">']
    for fid, t_es, t_en, w_es, w_en, keys, off in FLAGS:
        tag = L("Lista oficial de AHCCCS", "On an official AHCCCS list") if off and "tr" in keys else (L("Fuente oficial", "Official source") if off else L("Señal nuestra, no oficial", "Our addition, not official"))
        cls = "flag" + ("" if off else " ours")
        srcs = ", ".join(a(k, lang, cls=None).replace("<a ", "<a ", 1) for k in keys)
        s.append(f'<li class="{cls}"><h3>{e(L(t_es, t_en))}</h3><p class="why"><strong>{L("Por qué", "Why")}:</strong> {e(L(w_es, w_en))}</p><p class="tagline"><span class="tag">{tag}</span> {L("Fuente", "Source")}: {srcs}</p></li>')
    s.append('</ul>')
    s.append(f'<h3>{L("Otras señales que AHCCCS enumera", "Other flags AHCCCS lists")}</h3><ul class="list">' + "".join(f"<li>{e(x)}</li>" for x in MORE[lang]) + "</ul>")
    s.append(src_block(["tr", "four", "rf", "sl"], lang) + '</section>')
    out.append("".join(s))

    # 2 check
    c = [f'<section class="panel card" id="{p}-check" tabindex="-1" aria-labelledby="{p}-check-h"><h2 id="{p}-check-h">2. {L("Cómo revisar una licencia", "How to check a license")}</h2>',
         f'<p>{L("AHCCCS recomienda estos pasos para revisar a un proveedor. Hazlos en orden, con el nombre del lugar y de la empresa.", "AHCCCS recommends these steps to review a provider. Do them in order, with the name of the place and of the company behind it.")}</p>',
         '<ol class="steps">']
    c.append(f'<li><p><strong>{L("Directorio de proveedores de AHCCCS.", "AHCCCS provider directory.")}</strong> {L("Busca si es un proveedor registrado de Medicaid.", "See if it is a registered Medicaid provider.")}</p><div class="calls">{a("dir", lang, L("Abrir el directorio de AHCCCS", "Open the AHCCCS directory"), "btn primary")}</div></li>')
    c.append(f'<li><p><strong>{L("Lista de suspensiones de AHCCCS.", "AHCCCS suspension list.")}</strong> {L("Mira si el proveedor está suspendido ahora. La lista solo tiene a quienes están suspendidos hoy: si ya se resolvió la suspensión, no aparece.", "See if the provider is suspended now. The list only has providers who are suspended today: once a suspension is resolved, the provider is removed.")}</p><div class="calls">{a("susp", lang, L("Abrir la lista de suspensiones (inglés)", "Open the suspension list"), "btn secondary")}</div></li>'.replace('class="btn secondary" href', 'class="btn secondary" href', 1))
    c.append(f'<li><p><strong>AZ Care Check (ADHS).</strong> {L("Si está registrado y no suspendido, busca su licencia, deficiencias y acciones correctivas. AZ Care Check tiene un filtro «Sober Living Homes». Por ley, ADHS en la mayoría de los casos no puede compartir las direcciones de las casas de vida sobria, así que busca por nombre.", "If it is registered and not suspended, look for its license, deficiencies and corrective actions. AZ Care Check has a \"Sober Living Homes\" filter. By state law, ADHS in most cases cannot share sober living home addresses, so search by name.")}</p><div class="calls">{a("cc", lang, L("Abrir AZ Care Check (inglés)", "Open AZ Care Check"), "btn primary")}</div><p class="hint">{L("Preguntas sobre una licencia: AZ Care Check dice que llames a la División de Licencias de ADHS, 602-542-1025. La página de contacto de ADHS lista este mismo número como información general al público. Relevo: 711.", "Questions about a license: AZ Care Check says to contact the ADHS Licensing Division at 602-542-1025. The ADHS contact page lists this same number as general public information. Relay: 711.")}</p><div class="calls"><a class="btn call" href="tel:+16025421025">{L("Llamar a ADHS: 602-542-1025", "Call ADHS: 602-542-1025")}</a></div></li>')
    c.append(f'<li><p><strong>{L("Licencia profesional.", "Professional license.")}</strong> {L("Si el lugar dice tener enfermeros, consejeros, médicos o psicólogos, busca a cada persona en su junta: Junta de Enfermería de Arizona, Junta de Examinadores de Salud Conductual, Junta Médica de Arizona (médicos y asistentes médicos) o Junta de Examinadores de Psicólogos.", "If the place says it has nurses, counselors, doctors or psychologists, look each person up with their board: Arizona Board of Nursing, Board of Behavioral Health Examiners, Arizona Medical Board (doctors and physician assistants) or Board of Psychologist Examiners.")}</p></li>')
    c.append('</ol>')
    c.append(f'<div class="tip"><h3>{L("Lo que estas búsquedas no te dicen", "What these searches do not tell you")}</h3><ul class="list"><li>{L("AZ Care Check dice que su información se cree exacta pero no está garantizada.", "AZ Care Check says its information is believed to be accurate but is not guaranteed.")}</li><li>{L("La hoja informativa de AHCCCS dice que una casa de vida sobria no es elegible para pagos de AHCCCS, así que quizá no esté en el directorio: para esas casas, el paso que importa es AZ Care Check. Una clínica o un centro residencial de tratamiento que le cobra a AHCCCS sí debería estar en el directorio.", "The AHCCCS flier says a sober living home is not eligible for AHCCCS payment, so it may not be in the directory: for those homes, the step that matters is AZ Care Check. A clinic or residential treatment facility that bills AHCCCS should be in the directory.")}</li><li>{L("Que no esté en una lista no significa que sea seguro. Si algo no cuadra, reporta (sección 3).", "Not being on a list does not mean it is safe. If something does not add up, report it (section 3).")}</li></ul></div>')
    c.append(f'<div class="calls">{a("four", lang, L("Hoja informativa de AHCCCS con preguntas para hacer (PDF, inglés)", "AHCCCS flier with questions to ask (PDF)"), "btn secondary")}</div>')
    c.append(src_block(["dirp", "susp", "cc", "bbhl", "four"], lang) + '</section>')
    out.append("".join(c))

    # 3 help
    h = [f'<section class="panel card" id="{p}-help" tabindex="-1" aria-labelledby="{p}-help-h"><h2 id="{p}-help-h">3. {L("Números y ayuda oficial", "Official numbers and help")}</h2>',
         f'<p>{L("Solo números y formularios de agencias del gobierno. Cada uno dice de qué página sale.", "Only numbers and forms from government agencies. Each one says which page it comes from.")}</p>']
    def org(title, body, calls, srcs):
        return f'<div class="org"><h3>{title}</h3>{body}<div class="calls">{calls}</div><p class="hint">{L("Fuente", "Source")}: {srcs}</p></div>'
    h.append(f'<h3 class="grp">{L("Para reportar", "To report")}</h3>')
    h.append(org(L("AHCCCS, Oficina del Inspector General: fraude de proveedores", "AHCCCS Office of Inspector General: provider fraud"),
        f'<p>{L("Cualquiera puede reportar y se puede hacer de forma anónima, dice AHCCCS.", "Anyone can report, and you may remain anonymous, AHCCCS says.")}</p>',
        f'<a class="btn call" href="tel:+16024174045">{L("En Arizona: 602-417-4045", "In Arizona: 602-417-4045")}</a><a class="btn call" href="tel:+18884876686">{L("Solo fuera de Arizona: 888-487-6686", "Outside Arizona only: 888-487-6686")}</a>{a("form", lang, L("Formulario en línea (inglés)", "Online form"), "btn secondary")}',
        a("rf", lang)))
    h.append(org(L("Procuraduría General de Arizona: fraude de Medicaid", "Arizona Attorney General: Medicaid fraud"),
        f'<p>{L("La Unidad de Control de Fraude de Medicaid recibe quejas de fraude de AHCCCS y de abuso, negligencia o explotación financiera por proveedores de Medicaid. Número de la oficina de la Procuraduría General (la página de la MFCU lo lista solo como contacto de la oficina):", "The Medicaid Fraud Control Unit takes complaints about AHCCCS fraud and about abuse, neglect or financial exploitation by Medicaid providers. Attorney General office number (the MFCU page lists it only as the office contact):")} (602) 542-5025.</p>',
        f'<a class="btn call" href="tel:+16025425025">{L("Llamar a la oficina de la Procuraduría: (602) 542-5025", "Call the AG office: (602) 542-5025")}</a>{a("mfcu", lang, L("Formulario de queja (inglés)", "Complaint form"), "btn secondary")}',
        a("mfcu", lang)))
    h.append(org(L("ADHS: quejas sobre un lugar con licencia, o sin licencia", "ADHS: complaints about a licensed or unlicensed place"),
        f'<p>{L("ADHS puede investigar a un lugar sin licencia que opere como uno que la necesita, según la hoja informativa de AHCCCS.", "ADHS can investigate an unlicensed place operating in a way that requires a license, according to the AHCCCS flier.")}</p>',
        f'{a("adhsf", lang, L("Formulario de queja de ADHS (inglés)", "ADHS complaint form"), "btn secondary")}<a class="btn call" href="tel:+16025421025">{L("Información general de ADHS: 602-542-1025", "ADHS general information: 602-542-1025")}</a>',
        a("four", lang) + "; " + a("bbhl", lang)))
    h.append(f'<h3 class="grp">{L("Para pedir ayuda", "To get help")}</h3>')
    h.append(org(L("988: línea de crisis", "988: crisis lifeline"),
        f'<p>{L("Apoyo gratis y confidencial las 24 horas para personas en angustia. Llama o manda un texto al 988.", "Free, confidential 24-hour support for people in distress. Call or text 988.")}</p>',
        f'<a class="btn call" href="tel:988">{L("Llamar al 988", "Call 988")}</a><a class="btn call" href="sms:988">{L("Mandar un texto al 988", "Text 988")}</a>', a("sam", lang)))
    h.append(org(L("Línea nacional de SAMHSA", "SAMHSA National Helpline"),
        f'<p>{L("Información y referencias de tratamiento, gratis y confidenciales, las 24 horas, todos los días.", "Free, confidential treatment referral and information, 24 hours a day, every day.")}</p>',
        f'<a class="btn call" href="tel:+18006624357">{L("Llamar al 1-800-662-4357", "Call 1-800-662-4357")}</a>', a("sam", lang) + "; " + a("ft", lang)))
    h.append(org(L("FindTreatment.gov: buscar tratamiento", "FindTreatment.gov: find treatment"),
        f'<p>{L("Buscador oficial de SAMHSA, confidencial y anónimo, de tratamiento para trastornos de salud mental y de uso de sustancias.", "SAMHSA official locator, confidential and anonymous, for mental health and substance use treatment.")}</p>',
        f'{a("ft", lang, L("Abrir FindTreatment.gov", "Open FindTreatment.gov"), "btn primary")}<a class="btn secondary" href="https://findtreatment.gov/es" rel="noopener noreferrer">FindTreatment.gov en español</a>', a("ft", lang)))
    h.append(org(L("Línea de crisis de salud conductual de Arizona", "Arizona behavioral health crisis line"),
        f'<p>{L("Atiende las 24 horas a cualquier residente de Arizona, aunque no tenga seguro, según AHCCCS.", "Open 24/7 to any Arizona resident, even without insurance, according to AHCCCS.")}</p>',
        f'<a class="btn call" href="tel:+18445344673">{L("Llamar al 1-844-534-4673 (1-844-53-4HOPE)", "Call 1-844-534-4673 (1-844-53-4HOPE)")}</a>', a("tr", lang)))
    h.append(f'<div class="calls"><a class="btn call emergency big" href="tel:911">{L("Emergencia: llamar al 911", "Emergency: call 911")}</a></div>')
    h.append(src_block(["rf", "form", "mfcu", "adhsf", "sam", "ft", "tr"], lang) + '</section>')
    out.append("".join(h))

    # 4 tribal
    T = [("Navajo Nation", "928-871-4811"), ("Phoenix", "602-364-5039"), ("Tucson", "520-295-2405")]
    U = [("Native American Connections (Phoenix)", "602-254-3247"), ("Native Health (Phoenix)", "602-279-5262"),
         ("Native Americans for Community Action (Flagstaff)", "928-526-2968"), ("Tucson Indian Center (Tucson)", "520-884-7131")]
    R = [("Gila River", "1-888-484-8526", " ext. 7100"), ("Navajo Nation", "1-866-841-0277", ""), ("Pascua Yaqui", "520-879-6060", ""), ("White Mountain Apache", "928-338-4811", "")]
    def li(name, num, ext=""):
        return f'<li>{e(name)}: <a href="{tel(num)}">{num}</a>{ext}</li>'
    t = [f'<section class="panel card" id="{p}-tribal" tabindex="-1" aria-labelledby="{p}-tribal-h"><h2 id="{p}-tribal-h">4. {L("Para miembros de comunidades tribales", "For tribal community members")}</h2>',
         f'<p>{L("AHCCCS tiene una página para miembros tribales. Dice: «Si un proveedor te ofrece incentivos, ¡es una señal de alarma! No tengas miedo de pedir ayuda.» Estos números vienen de esa página.", "AHCCCS has a page for tribal members. It says: \"If you are offered incentives from a provider, that is a red flag! Do not be afraid to reach out for help.\" These numbers come from that page.")}</p>',
         f'<h3>{L("Servicio de Salud para Indígenas (IHS): referencias", "Indian Health Service (IHS): referrals")}</h3><ul class="phones">' + "".join(li(*x) for x in T) + '</ul>',
         f'<h3>{L("Programas de salud indígena urbanos", "Urban Indian health programs")}</h3><p class="hint">{L("Si vives en una ciudad y no hay un centro IHS o tribal 638 cerca.", "If you live in a city and there is no IHS or tribal 638 facility nearby.")}</p><ul class="phones">' + "".join(li(*x) for x in U) + '</ul>',
         f'<h3>{L("Autoridades regionales tribales de salud conductual (TRBHA)", "Tribal Regional Behavioral Health Authorities (TRBHA)")}</h3><p class="hint">{L("Si te asignaron a una TRBHA para tu atención de salud conductual.", "If you are assigned to a TRBHA for your behavioral health care.")}</p><ul class="phones">' + "".join(li(*x) for x in R) + '</ul>',
         f'<p>{L("AHCCCS también ofrece materiales para compartir en la comunidad (kits de difusión y para trabajadores de primera línea).", "AHCCCS also offers materials to share in the community (outreach and frontline worker toolkits).")}</p>',
         f'<div class="calls">{a("tr", lang, L("Abrir la página tribal de AHCCCS (inglés)", "Open the AHCCCS tribal page"), "btn primary")}</div>',
         src_block(["tr"], lang), '</section>']
    out.append("".join(t))

    out.append(f'<section class="panel" aria-labelledby="{p}-note-h"><h2 id="{p}-note-h">{L("Sobre esta página", "About this page")}</h2><p>{L("Es una guía gratis hecha por una persona, sin anuncios y sin cobrar. No pertenece a AHCCCS, ADHS, la Procuraduría General ni SAMHSA. Si encuentras un número o enlace que ya no funciona, dilo en el repositorio de esta página.", "This is a free guide made by one person, with no ads and no charge. It does not belong to AHCCCS, ADHS, the Attorney General or SAMHSA. If you find a number or link that no longer works, say so in this page\'s repository.")}</p></section>')
    out.append('</div>')
    return "\n".join(out)

def jsonld():
    items = [("AHCCCS: Sober Living Fraud Response", SRC["sl"][0]), ("AZ Care Check (ADHS)", SRC["cc"][0]),
             ("AHCCCS Online Provider Directory", SRC["dir"][0]), ("AHCCCS: Report Fraud, Waste, and Abuse", SRC["rf"][0]),
             ("AHCCCS: Tribal Resources", SRC["tr"][0]), ("SAMHSA: Mental Health and Substance Use Helplines", SRC["sam"][0])]
    d = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE_URL + "#org", "name": "Verifica tu vivienda sobria", "url": SITE_URL,
         "logo": SITE_URL + "apple-touch-icon.png",
         "description": "Free, ad-free, zero-tracking page in Spanish and English that links official Arizona sources to check sober living homes and treatment offers."},
        {"@type": "WebSite", "@id": SITE_URL + "#website", "url": SITE_URL, "name": "Verifica tu vivienda sobria", "description": DESC["es"], "inLanguage": ["es", "en"], "publisher": {"@id": SITE_URL + "#org"}},
        {"@type": "WebPage", "@id": SITE_URL + "#webpage", "url": SITE_URL, "name": TITLE["es"], "description": DESC["es"], "inLanguage": ["es", "en"],
         "isPartOf": {"@id": SITE_URL + "#website"}, "publisher": {"@id": SITE_URL + "#org"}, "dateModified": CHECKED,
         "primaryImageOfPage": {"@type": "ImageObject", "url": SITE_URL + "og-image.png", "width": 1200, "height": 630},
         "about": {"@type": "Thing", "name": "Checking sober living homes and treatment offers in Arizona"}},
        {"@type": "ItemList", "@id": SITE_URL + "#sources", "name": "Official Arizona and federal sources", "inLanguage": ["es", "en"], "numberOfItems": len(items),
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(items)]}]}
    return json.dumps(d, indent=1, ensure_ascii=False)

def page():
    og_alt = "Verifica tu vivienda sobria, Arizona. Check a sober living home before you move in."
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE["es"])}</title>
<meta name="description" content="{e(DESC["es"])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{SITE_URL}">
<link rel="alternate" hreflang="es" href="{SITE_URL}">
<link rel="alternate" hreflang="en" href="{SITE_URL}">
<link rel="alternate" hreflang="x-default" href="{SITE_URL}">
<meta property="og:site_name" content="Verifica tu vivienda sobria">
<meta property="og:title" content="{e(TITLE["es"])}">
<meta property="og:description" content="{e(DESC["es"])}">
<meta property="og:image" content="{SITE_URL}og-image.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_US">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(TITLE["es"])}">
<meta name="twitter:description" content="{e(DESC["es"])}">
<meta name="twitter:image" content="{SITE_URL}og-image.png">
<meta name="twitter:image:alt" content="{e(og_alt)}">
<meta name="theme-color" content="#0f5c57">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<script type="application/ld+json">{jsonld()}</script>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; manifest-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<link rel="stylesheet" href="style.css">
<noscript><link rel="stylesheet" href="noscript.css"></noscript>
</head>
<body>
<a class="skip es" href="#main">Ir al contenido</a>
<a class="skip en" href="#main" lang="en">Skip to content</a>
<header class="top">
  <div class="brand">
    <h1 class="es">Verifica tu vivienda sobria <span class="where">Antes de mudarte · Arizona</span></h1>
    <h1 class="en" lang="en">Check a sober living home <span class="where">Before you move in · Arizona</span></h1>
  </div>
  <div class="langs no-print" role="group" aria-label="Idioma / Language">
    <button type="button" id="lang-es" data-lang="es" lang="es" aria-label="ES, Español" aria-pressed="true">ES</button>
    <button type="button" id="lang-en" data-lang="en" lang="en" aria-label="EN, English" aria-pressed="false">EN</button>
  </div>
</header>
<main id="main" tabindex="-1">
{build_lang("es")}
{build_lang("en")}
<section class="panel no-print" id="desalojo"><div class="es"><h2 id="desalojo-h">{EV["es"]["h"]}</h2>{evict_body("es")}</div><div class="en" lang="en"><h2 id="desalojo-h-en">{EV["en"]["h"]}</h2>{evict_body("en")}</div></section>
<section class="panel no-print" id="mas-ayuda"><div class="es"><h2 id="mas-ayuda-h">Más ayuda</h2><p>Otras páginas gratuitas que te pueden servir.</p><div class="calls"><a class="btn secondary" href="https://camino.earth/es-real-esta-llamada-az/">¿Es real esta llamada o anuncio?</a><a class="btn secondary" href="https://camino.earth/verifica-tu-ayuda-az/">Verifica a quien te ayuda con inmigración</a><a class="btn secondary" href="https://camino.earth/">Ayuda en Phoenix: todas las herramientas</a></div></div><div class="en" lang="en"><h2 id="mas-ayuda-h-en">More help</h2><p>Other free pages that may help.</p><div class="calls"><a class="btn secondary" href="https://camino.earth/es-real-esta-llamada-az/?lang=en">Is this call or ad real?</a><a class="btn secondary" href="https://camino.earth/verifica-tu-ayuda-az/?lang=en">Check who is helping with your immigration case</a><a class="btn secondary" href="https://camino.earth/en/" lang="en">Help in Phoenix: all the tools</a></div></div></section>
</main>
<footer>
  <p class="es">Este sitio no tiene analíticas, cookies, formularios ni anuncios y no guarda nada. Estará alojado en GitHub Pages, que puede guardar registros estándar de visitas que nosotros no podemos ver. No somos parte de AHCCCS, ADHS, la Procuraduría General de Arizona ni SAMHSA. No es consejo legal ni médico. Emergencia: 911.</p>
  <p class="en" lang="en">This site has no analytics, cookies, forms or ads and saves nothing. It will be hosted on GitHub Pages, which may keep standard visit logs that we cannot see. We are not part of AHCCCS, ADHS, the Arizona Attorney General or SAMHSA. This is not legal or medical advice. Emergency: 911.</p>
  <p>Verifica tu vivienda sobria · MIT</p>
</footer>
<script src="app.js"></script>
</body>
</html>
'''

if __name__ == "__main__":
    out = page()
    assert chr(0x2014) not in out, "em dash"
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
    print("index.html", len(out), "bytes")
