-- Filtre IMSV :
--  (1) NUMÉROTE AUTOMATIQUEMENT les exercices, par catégorie, dans l'ordre du
--      document, et met en forme le titre. Titre source :
--         « Exercice|Catégorie|niveau|Objectif »   (PAS de numéro à la main)
--      Rendu : « ✎ Exercice S.1   …   Catégorie · Ox · ★★☆ ». Le préfixe vient de
--      la catégorie : Socle→S, Transfert→T, Renforcement→R, Dépassement→D,
--      Complément→C (sinon 1re lettre). Le compteur repart à chaque rendu de
--      document : réordonner les exercices les renumérote tout seul.
--      En HTML : ancre #exercice-<S1> + petit lien « # ». (Un ancien « Exercice 5|… »
--      reste toléré : le numéro écrit est ignoré.)
--  (2) « énoncés seuls » (IMSV_ENONCES=1) : retire les aides et les callouts
--      non-exercice (sauf les consignes « tip »).
--  (4) SOLUTIONS : un bloc « .reponse » (réponse finale, toujours visible, filet à gauche) suivi
--      d'un bloc « .details » (explication complète). Sur le site, l'explication est repliée
--      sous « Je veux plus de détails » (<details>) ; en PDF, elle est imprimée en entier.
--  (3) AIDES en PDF « complet » (typst) : convertit les onglets (indice /
--      solution / piège) en boîtes légères à filet de couleur, fond blanc, titre
--      en gras coloré (« Indice 1 », pas « INDICE 1 »). En HTML, les onglets
--      (.panel-tabset) sont laissés intacts.
--  (5) QCM : un exercice entouré de « ::: {.qcm} » devient cochable sur le site (js/qcm.js, chargé
--      automatiquement, boutons ajoutés) ; en PDF, chaque choix est précédé d'une case à cocher.

local SYMBOLE = "✎"
local counters = {}   -- compteur par préfixe, pour la durée d'un rendu de document
local PREFIX = {
  ["Socle"] = "S", ["Transfert"] = "T",
  ["Renforcement"] = "R", ["Dépassement"] = "D", ["Complément"] = "C",
}

local function stars(n)
  n = math.floor(tonumber(n) or 1)
  if n < 1 then n = 1 end
  if n > 3 then n = 3 end
  return string.rep("★", n) .. string.rep("☆", 3 - n)
end

local function trim(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end

function Callout(el)
  local t = pandoc.utils.stringify(el.title or "")
  local after = t:match("^Exercice%s*(.-)%s*$")
  local cat, niv, obj
  if after then
    after = after:gsub("^%d+%s*", ""):gsub("^|%s*", "")   -- tolère un ancien numéro / pipe de tête
    cat, niv, obj = after:match("^([^|]+)|(%d+)|([^|]+)$")
    if not cat then cat, niv = after:match("^([^|]+)|(%d+)$") end
  end
  if cat then
    cat = trim(cat)
    local p = PREFIX[cat] or cat:sub(1, 1):upper()
    counters[p] = (counters[p] or 0) + 1
    local numstr = p .. "." .. counters[p]
    local right = cat .. (obj and (" · " .. obj) or "") .. " · " .. stars(niv)
    local title = {
      pandoc.Str(SYMBOLE), pandoc.Space(),
      pandoc.Strong({ pandoc.Str("Exercice"), pandoc.Space(), pandoc.Str(numstr) }),
    }
    if quarto.doc.is_format("typst") then
      table.insert(title, pandoc.RawInline("typst", "#h(1fr) "))
      table.insert(title, pandoc.Str(right))
    else
      local id = "exercice-" .. p .. counters[p]
      table.insert(title, 1, pandoc.RawInline("html", '<span class="exo-anchor" id="' .. id .. '"></span>'))
      table.insert(title, pandoc.RawInline("html", ' <a class="exo-hash" href="#' .. id .. '" title="Lien vers cet exercice">#</a>'))
      table.insert(title, pandoc.RawInline("html", '<span class="exo-meta">' .. right .. '</span>'))
    end
    el.title = title
    el.icon = false
    return el
  end

  if os.getenv("IMSV_ENONCES") == "1" and el.type ~= "tip" then
    return {}
  end
  return el
end

-- Couleur du filet selon l'onglet d'aide.
local function aide_color(label)
  local l = label:lower()
  if l:find("indice") then return "#2f6fb0"       -- bleu
  elseif l:find("solution") then return "#2e7d46" -- vert
  elseif l:find("pi") then return "#b5561f"        -- ambre (piège)
  else return "#555555" end
end

-- QCM (structure de js/qcm.js : .qcm > encadré « Exercice » > .qcm-q[data-correct=k] > .qcm-choix > liste) :
--  - en PDF, chaque choix est précédé d'une case à cocher ;
--  - sur le site, un bloc .qcm sans boutons reçoit « Valider » / « Recommencer » / score, et la page charge
--    js/qcm.js (sauf si elle le charge déjà, comme les pages de la récap).
local ACTIONS = '<div class="qcm-actions"><button type="button" class="qcm-valider">Valider</button>' ..
  '<button type="button" class="qcm-reset">Recommencer</button><span class="qcm-score" aria-live="polite"></span></div>'
local has_qcm = false

local function has_class(el, name)
  for _, c in ipairs(el.classes) do if c == name then return true end end
  return false
end

local function qcm_div(el)
  if has_class(el, "qcm-choix") and quarto.doc.is_format("typst") then
    -- choix précédés d'une case à cocher : la liste est placée dans un bloc typst où le marqueur est une case
    local out = pandoc.Blocks({})
    for _, b in ipairs(el.content) do
      if b.t == "BulletList" then
        out:insert(pandoc.RawBlock("typst",
          "#[#set list(marker: box(width: 0.75em, height: 0.75em, stroke: 0.6pt, baseline: 0.05em), body-indent: 0.6em)"))
        out:insert(b)
        out:insert(pandoc.RawBlock("typst", "]"))
      else
        out:insert(b)
      end
    end
    el.content = out
    return el
  end
  if has_class(el, "qcm") and quarto.doc.is_format("html") then
    has_qcm = true
    local deja = false
    -- les boutons écrits en HTML par make-wooclap.py (pages de la récap) sont lus par pandoc
    -- comme un Div .qcm-actions (native_divs), pas comme un RawBlock : tester les deux
    el:walk({
      RawBlock = function(r) if r.text:find("qcm%-actions") then deja = true end end,
      Div = function(d) if has_class(d, "qcm-actions") then deja = true end end })
    if not deja then el.content:insert(pandoc.RawBlock("html", ACTIONS)) end
    return el
  end
end

function Div(el)
  local q = qcm_div(el)
  if q then return q end

  local is_aide = false
  for _, c in ipairs(el.classes) do if c == "aides" then is_aide = true end end

  if os.getenv("IMSV_ENONCES") == "1" then
    for _, c in ipairs(el.classes) do
      if c == "aides" or c == "panel-tabset" then return {} end
    end
    return el
  end

  -- Solution : « .reponse » = réponse finale, toujours visible ; « .details » = explication
  -- complète, repliée sur le site sous « Je veux plus de détails », imprimée en entier en PDF.
  local is_rep, is_det = false, false
  for _, c in ipairs(el.classes) do
    if c == "reponse" then is_rep = true end
    if c == "details" then is_det = true end
  end
  if is_det then
    if quarto.doc.is_format("html") then
      local out = { pandoc.RawBlock("html",
        '<details class="imsv-details"><summary>Je veux plus de détails</summary><div class="imsv-expl">') }
      for _, b in ipairs(el.content) do out[#out + 1] = b end
      out[#out + 1] = pandoc.RawBlock("html", "</div></details>")
      return out
    end
    return el.content
  end
  if is_rep and quarto.doc.is_format("typst") then
    local out = { pandoc.RawBlock("typst",
      "#block(width:100%, above:6pt, below:5pt, stroke:(left: 1pt + black), inset:(left:7pt, y:2pt))[") }
    for _, b in ipairs(el.content) do out[#out + 1] = b end
    out[#out + 1] = pandoc.RawBlock("typst", "]")
    return out
  end

  -- PDF « complet » : transformer les onglets d'aide en boîtes à filet coloré.
  if is_aide and quarto.doc.is_format("typst") then
    local tab = el.content[1]
    if tab and tab.attributes and tab.attributes.__quarto_custom_type == "Tabset" then
      local sc, out = tab.content, {}
      local k = 1
      while k <= #sc do
        local body, titleblk = sc[k], sc[k + 1]   -- scaffolds par paires : [contenu, titre]
        if titleblk then
          local label = trim(pandoc.utils.stringify(titleblk))
          out[#out + 1] = pandoc.RawBlock("typst",
            '#aidebox("' .. label .. '", rgb("' .. aide_color(label) .. '"))[')
          if body and body.content then
            for _, b in ipairs(body.content) do out[#out + 1] = b end
          end
          out[#out + 1] = pandoc.RawBlock("typst", "]")
        end
        k = k + 2
      end
      el.content = out
    end
    return el
  end

  return el
end

-- Tableaux de signes et de variations : un tableau dont la première case d'en-tête est « $x$ »
-- reçoit la classe « tv » sur le SITE (compact, centré, quadrillé : voir theme.scss). Rien à écrire dans les sources.
function Table(el)
  if not quarto.doc.is_format("html") then return nil end
  local head = el.head and el.head.rows and el.head.rows[1]
  local c = head and head.cells and head.cells[1]
  if c and pandoc.utils.stringify(c.contents) == "x" then
    el.classes:insert("tv")
    return el
  end
end

function Pandoc(doc)
  if quarto.doc.is_format("typst") then
    table.insert(doc.blocks, 1, pandoc.RawBlock("typst", "#let fa-fire = () => none"))
    -- Encadrés (exercices) : le gabarit Quarto fixe breakable:false, et un exercice plus haut qu'une page
    -- débordait en bas de page. Même dessin et même structure que le gabarit (block [titre, corps], que la
    -- règle « show figure » de Quarto démonte pour les encadrés référencés) ; le titre reste collé au corps,
    -- et le corps ne se coupe QUE s'il dépasse 22 cm.
    table.insert(doc.blocks, 1, pandoc.RawBlock("typst", [[
#let callout(body: [], title: "Callout", background_color: rgb("#dddddd"), icon: none, icon_color: black, body_background_color: white) = {
  block(
    breakable: true,
    fill: background_color,
    stroke: (paint: icon_color, thickness: 0.5pt, cap: "round"),
    width: 100%,
    radius: 2pt,
    block(inset: 1pt, width: 100%, below: 0pt, sticky: true,
      block(fill: background_color, width: 100%, inset: 8pt)[#if icon != none [#text(icon_color, weight: 900)[#icon] ]#title]) +
    if (body != []) {
      layout(size => {
        let corps(brk) = block(inset: 1pt, width: 100%, breakable: brk,
          block(fill: body_background_color, width: 100%, inset: 8pt, breakable: brk, body))
        corps(measure(block(width: size.width, corps(false))).height > 22cm)
      })
    })
}]]))
    table.insert(doc.blocks, 1, pandoc.RawBlock("typst",
      '#let aidebox(label, col, body) = block(width:100%, above:7pt, below:0pt, breakable:true, ' ..
      'stroke: 0.6pt + col, radius: 3pt, inset: (x:9pt, y:7pt), fill: white)[' ..
      '#text(size:0.9em, weight:700, fill:col)[#label] #v(2pt) #body]'))
  end
  -- Corrigé des exos masqué sur le SITE : « corrige-exos: false » dans
  -- seances/<seance>/_metadata.yml retire les blocs d'aides (coups de pouce + solutions).
  if quarto.doc.is_format("html") and has_qcm then
    local charge = false
    doc:walk({ RawBlock = function(r) if r.text:find("qcm%.js") then charge = true end end })
    if not charge then
      doc.blocks:insert(pandoc.RawBlock("html", [[
<script>
(function () {
  var m = document.querySelector('meta[name="quarto:offset"]');
  var s = document.createElement('script');
  s.src = (m ? m.getAttribute('content') : '') + 'js/qcm.js';
  document.body.appendChild(s);
})();
</script>]]))
    end
  end
  if quarto.doc.is_format("html") then
    local m = doc.meta and doc.meta["corrige-exos"]
    local off = (m == false) or (m ~= nil and pandoc.utils.stringify(m) == "false")
    if off then
      doc = doc:walk({ Div = function(el)
        for _, c in ipairs(el.classes) do if c == "aides" then return {} end end
      end })
    end
  end
  return doc
end
