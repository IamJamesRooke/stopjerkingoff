-- Listening edition (EPUB for a text-to-speech reader such as ElevenReader).
-- Same words as the book, shaped for the ear: no drawings, no bold, no all-caps shouting,
-- chapter and part numbers spoken in the headings, and the Appendix and long Attribution
-- replaced by short spoken credits (tools/listen_epub.sh leaves those two files out).

local ones = {"One","Two","Three","Four","Five","Six","Seven","Eight","Nine","Ten","Eleven","Twelve"}
local keep_caps = { LORD = "Lord", FBI = true, TV = true, ATM = true, VICE = true, CC = true }
local chapter, part = 0, 0

local function sentence_case(inlines)
  -- lower-case runs of capitals; capitalize the first letter of each sentence again
  local start = true
  return pandoc.walk_inline(pandoc.Span(inlines), {
    Str = function(s)
      local t = s.text
      local word = t:match("^[%p]*([%a']+)")
      if word and word:upper() == word and #word:gsub("'", "") >= 2 and keep_caps[word] ~= true then
        if type(keep_caps[word]) == "string" then t = t:gsub(word, keep_caps[word], 1)
        else
          t = t:lower()
          if start then t = t:gsub("^([%p]*)(%a)", function(p, c) return p .. c:upper() end, 1) end
        end
      end
      start = t:match("[%.!?][\"”’]?$") ~= nil
      return pandoc.Str(t)
    end,
  }).content
end

function Image() return {} end
function Strong(el) return el.content end
function Link(el) return el.content end
function Str(el)
  if el.text:find("²") then return pandoc.Str((el.text:gsub("²", ""))) end
end

function Para(el)
  local has = false
  for _, i in ipairs(el.content) do
    if i.t == "Str" and i.text:match("%u%u%u") and not i.text:match("LORD") then has = true end
  end
  if has then el.content = sentence_case(el.content) end
  -- a paragraph that held only a drawing is now empty
  if #el.content == 0 then return {} end
  return el
end

function Header(el)
  if el.level ~= 1 then return el end
  local title = pandoc.utils.stringify(el.content)
  local p = title:match("^%(PART%*?%)%s*(.+)$")
  if p then
    part = part + 1
    el.content = { pandoc.Str("Part " .. (ones[part] or tostring(part)) .. ": " .. p) }
    el.classes:insert("unnumbered")
    return el
  end
  if el.classes:includes("unnumbered") then return el end
  chapter = chapter + 1
  local inl = pandoc.List({ pandoc.Str("Chapter " .. chapter .. "."), pandoc.Space() })
  inl:extend(el.content)
  el.content = inl
  el.classes:insert("unnumbered")
  return el
end
