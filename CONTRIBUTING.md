# Contributing to VEX Tutorials

Thanks for your interest in making VEX Tutorials better! Whether you're fixing a typo or writing a full tutorial, your contribution helps the VEX IQ community.

## Ways to Contribute

### Fix typos or improve explanations
Found a mistake or unclear explanation? Submit a quick PR or open an issue.

### Add a new tutorial
We especially need help with intermediate and advanced topics. See the "Writing Tutorials" section below.

### Share competition anecdotes
Real-world examples make tutorials more relatable. If you have a story about how a concept worked (or didn't) in competition, we'd love to include it.

### Suggest videos
Know a great VEX IQ programming video? Open an issue with the video link and why you recommend it.

### Report issues
Something broken or confusing? [Open an issue](https://github.com/anyaiyer21/vextutorials/issues/new).

## Getting Started

1. Fork this repository
2. Clone your fork: `git clone https://github.com/YOUR-USERNAME/vextutorials.git`
3. Install dependencies: `npm install`
4. Start the dev server: `npm run dev`
5. Make your changes
6. Test locally: `npm run build` (make sure it builds without errors)
7. Submit a pull request

## Writing Tutorials

Tutorials are written in MDX (Markdown with components) and live in `src/content/`.

### Frontmatter template

```yaml
---
title: "Your Tutorial Title"
description: "A one-sentence description of what this tutorial covers."
difficulty: "beginner"  # beginner, intermediate, or advanced
order: 1                # Position within the section
section: "beginner"     # Which section this belongs to
readingTime: "10 min read"
prerequisites:
  - "Previous Tutorial Name"
objectives:
  - "What the reader will learn, point 1"
  - "What the reader will learn, point 2"
---
```

### Content guidelines

- **Start with a "What you'll learn" section** — the objectives frontmatter creates this automatically
- **Use both Blocks and Python** for beginner and intermediate content
- **Python only** for advanced content
- **Short paragraphs** — 2-3 sentences max
- **Frequent headings** — readers should be able to scan
- **Code examples** — use fenced code blocks with `python` language
- **Real competition context** — mention how concepts apply in actual matches
- **End with a challenge** — give readers something to try on their own

### Code example format

Use standard fenced code blocks:

````md
```python
# Configure the drivetrain
left_motor = Motor(Ports.PORT1, False)
right_motor = Motor(Ports.PORT6, True)
drivetrain = Drivetrain(left_motor, right_motor, 200, 176)
```
````

## Code of Conduct

Be kind, be helpful, be welcoming. We're all here to help VEX IQ teams succeed.

## Questions?

Open an issue or start a discussion on GitHub. We're happy to help!
