# Image optimisation: Mobile PageSpeed findings

The two reports support optimising individual assets on demand. One large
GIF accounts for nearly all the estimated image savings on the laptop-build
post. PageSpeed did not flag any first-party images on the Codespaces post.
These results do not support converting existing WebP files in bulk or adding
an automatic conversion step.

## What the reports measured

These are mobile lab runs from 31 December 2026 using Lighthouse 13.9.0
with an emulated Moto G Power. The saved reports also include desktop runs;
the figures below are from the mobile sections. Neither report supplies
page-level field data. Estimated savings are not measured results from a
replacement asset.

| Published post | Mobile LCP | Image delivery findings |
| --- | ---: | --- |
| [Why I Automated My Laptop Build](https://tempered.works/posts/2024/02/27/why-i-automated-my-laptop-build/) | 0.9 s | `crying.gif` is 1,642 KiB. Lighthouse estimates 1,314 KiB savings from video encoding. A third-party avatar accounts for about 17 KiB of further estimated savings. |
| [GitHub Codespaces Pricing & Real-World Costs: One Year Later](https://tempered.works/posts/2025/06/07/github-codespaces-one-year-later/) | 0.9 s | No image delivery savings flagged on mobile. |

The laptop post's desktop report identifies the GIF as its largest contentful
paint (LCP) element; the mobile report does not identify it as an LCP image.
Treat this as a bandwidth opportunity, not a demonstrated mobile LCP problem.

## What to try

- For a new screenshot containing small text, try lossless WebP against the
  original PNG. Keep the smaller version if it remains readable at its
  published size and preserves any transparency. Keep the PNG if conversion
  gives no useful saving. Check display dimensions before changing codecs.
- If an animation is decorative, consider a still image before using a more
  efficient animation format. If the motion explains something, compare a
  short, user-controlled video with the source file. Do not make autoplay
  the default.
- For the laptop post, the crying GIF illustrates a reaction; its motion
  does not explain the laptop build. Compare a lightweight still with simply
  removing it. If changed, check the rendered post and repeat the mobile test
  to verify bytes transferred. Leave the Codespaces screenshots unchanged.

## Consultation and limits

Gemini's response to the [research prompt](01-gemini-image-formats.md) suggested
lossless WebP for text-heavy screenshots and video for substantial animations.
It did not inspect either report. The format recommendations are starting
points for testing actual assets, not measured savings or mandatory defaults.
Relevant references supplied by Gemini include
[web.dev's image format guide](https://web.dev/articles/choose-the-right-image-format)
and [its guide to replacing GIFs with video](https://web.dev/articles/replace-gifs-with-videos).
These sources were not independently fetched during this review. The raw
reports and consultation response remain in the Git-ignored `uploads/`
directory.
