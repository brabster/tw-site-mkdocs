# Adding blog images

Use this workflow for a newly supplied image. Work on that asset only; leave
existing published images alone unless the author asks to change them. See
[ADR 0002](decisions/0002-optimise-images-on-demand.md) for the rationale.

1. **Identify the intended post and what the image needs to convey.** Inspect
   the file's format, dimensions and size. If there is no clear destination
   or the subject is unclear, ask rather than guessing. Keep the original
   intact and write any converted version to a separate file.
2. **Choose a format and size for the page.** Use the [new-image guide](#new-image-guide)
   below. Make the published copy only as large as needed, but keep small
   text readable, including when readers need to enlarge a screenshot.
   Compare the candidate's file size and appearance with the original. Use
   available local tools; if conversion needs a new tool, ask before
   installing it or sending an image to an external service. Do not enable
   the bulk converter, the old image hook or the Zensical optimiser for this.
3. **Add the published copy to the post's `assets/` directory.** Link it with
   a relative path and use a figure with a useful caption. Describe what
   matters in the alt text; don't rely on colour alone. Set `width` and
   `height` in the image's aspect ratio to reserve space in the page. Use
   `loading=lazy` for clearly below-the-fold images, not for the hero or
   other images likely to be visible on first load.
4. **Check the rendered post.** Run `zensical build --strict` and verify the
   image URL, caption, aspect ratio and legibility at a narrow viewport.
   When the post is syndicated, follow the [RSS build steps](rss.md) and
   check the feed if the image is in the excerpt.

## New-image guide

| Source or use | First choice to try |
| --- | --- |
| PNG screenshot, diagram or other image with fine text | Compare lossless WebP with the PNG. Keep the smaller version if it preserves readability and transparency; otherwise keep PNG. |
| Photo | Try lossy WebP and check that the size saving is worthwhile without distracting artefacts. |
| GIF or screen recording | Use a still if motion is not needed. If motion conveys something the still cannot, compare a short video with playback controls and no autoplay. Animated WebP is an option for a short loop that needs transparency, but avoid forcing motion on readers. |
| Already small and clear | Leave the file as it is. Do not re-encode purely to change the extension. |

Figure markup for an image in a post:

```markdown
<figure markdown="span">
 ![The settings screen with notifications turned off](./assets/notifications.webp){ width=960 height=540 }
 <figcaption>Turn off notifications from the settings screen.</figcaption>
</figure>
```
