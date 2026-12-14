---
title: Example Technical Article
date: 2024-01-15 12:00:00 +0100
categories: [Vulnerability Research, Tool Development]
tags: [example, markdown, research]
description: An unpublished reference showing the Markdown and Chirpy features available for technical articles.
image:
  path: /assets/img/posts/example-article/featured.svg
  alt: A simple research workflow diagram
toc: true
math: true
mermaid: true
---

This draft is a formatting reference. It is not included in production builds. See the [About page](/about/) or the [Chirpy writing guide](https://chirpy.cotes.page/posts/write-a-new-post/) for more context.

## Research question

Use headings to keep long articles easy to scan. Inline values such as `0x41414141` and commands such as `python tools/new_post.py "Title"` use backticks.

> Record assumptions, scope, and evidence before drawing conclusions.

> Keep reproducible commands and raw observations close to the analysis.
{: .prompt-tip }

> Do not include secrets, client data, or sensitive targets in a public post.
{: .prompt-warning }

## Evidence table

| Item | Purpose | Status |
| --- | --- | --- |
| Request | Reproduce the behavior | Captured |
| Trace | Locate the failing path | Reviewed |
| Test | Confirm the hypothesis | Pending |

## Code and output

```python
from pathlib import Path


def load_sample(path: Path) -> bytes:
    """Read a local sample without changing it."""
    return path.read_bytes()
```

```console
$ python analyzer.py sample.bin
sha256: 0123456789abcdef...
```

## Local images

The front matter uses the same local asset as a featured image. Images for a real article should live in a directory named after its slug.

![Research workflow](/assets/img/posts/example-article/featured.svg)
_A local image with a caption._

## Mermaid diagram

```mermaid
flowchart LR
    A[Observe] --> B[Form a hypothesis]
    B --> C[Test safely]
    C --> D[Document evidence]
```

## Mathematical expressions

Inline expressions such as $2^{16}$ are supported when `math: true` is set. Display expressions work too:

$$
H(X) = -\sum_{i=1}^{n} p(x_i) \log_2 p(x_i)
$$

## Conclusion

Replace this example with evidence from your own work before publishing. To preview it locally, run Jekyll with the `--drafts` option.
