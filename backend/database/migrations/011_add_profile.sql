-- 011: long-form, sourced profile for an institution page.
--
-- profile = {
--   "updated": "YYYY-MM-DD",
--   "sections": [{"id", "title", "paragraphs": [..], "items": [{"name", "detail"}], "sources": [{"title", "url"}]}],
--   "faqs": [{"q", "a"}]
-- }
-- Every section lists the pages its facts were taken from; the page renders
-- the sections, an FAQ (with FAQPage structured data) and the sources.
ALTER TABLE schools ADD COLUMN IF NOT EXISTS profile jsonb;
