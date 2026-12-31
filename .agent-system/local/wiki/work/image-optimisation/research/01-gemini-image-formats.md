# Round 01: Image formats for a static blog

Compare current guidance with mobile PageSpeed Insights results before choosing
defaults for screenshots and animations. Save reports and unreviewed research
responses in `uploads/`, which Git ignores. Record reviewed findings and their
sources separately before relying on them.

**Target:** Gemini or another research system
**Chat:** New chat

--- prompt ---

Research current web image guidance for a static blog whose source images are
usually PNG screenshots and animated GIFs. The blog already publishes many
images as WebP. What should the author do for new images, and what evidence
would justify revisiting already published images?

Compare PNG, WebP and AVIF for static screenshots, including small text and
transparency. Compare GIF, animated WebP and video (WebM or MP4) where
animation matters, including readability, browser support, reduced motion and
accessibility. Distinguish format choices from image dimensions and loading
behaviour. Explain when leaving an image alone is the better choice.

For examples, consider the mobile PageSpeed Insights findings for these public
pages if reports are available:

- Why I Automated My Laptop Build (GIF):
  https://tempered.works/posts/2024/02/27/why-i-automated-my-laptop-build/
- GitHub Codespaces Pricing & Real-World Costs: One Year Later (WebP):
  https://tempered.works/posts/2025/06/07/github-codespaces-one-year-later/

If you cannot inspect the reports, say so and do not invent results. Give a
short decision guide, with links and brief supporting quotations from primary
sources such as Chrome for Developers, web.dev and MDN. Distinguish published
guidance, measurements and your recommendations. Note where results depend on
content, encoder settings, browser support or test conditions.
