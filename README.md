<p align="center">
  <img src="assets/banner.png" alt="ui-comparison" width="100%">
</p>

<p align="center"><b>English</b> · <a href="README.ko.md">한국어</a></p>

# ui-comparison

**Show a UI change in one AS-IS / TO-BE PNG.**

## What it is

An agent skill for comparing two versions of a web, mobile, or desktop interface. Use the skill to find screenshots from a Git revision or pull request, or run the compositor directly on local captures.

## Why it exists

A pull request often has separate images for each state. A feature may also introduce an entire step, leaving the two releases with different numbers of screens. One ordered image lets readers follow both versions without opening every attachment.

## What it does

- Places the earlier flow on the left and the updated flow on the right.
- Keeps each group's screenshots in the order supplied and preserves their aspect ratios.
- Uses the project's capture workflow when screenshots need to be made.
- Saves the comparison locally as a PNG and keeps existing files intact.

## Example

These captures show two versions of a small notification settings form rendered in Chromium at the same viewport. Both show the same preference values. [Demo source](examples/settings.html) · [Earlier capture](examples/before.png) · [Updated capture](examples/after.png)

![AS-IS and TO-BE comparison of a notification settings form](examples/comparison.png)

## Requirements

Python 3 and Pillow 10.1 or newer. For text outside ASCII, use `--font` with a local font file containing the required glyphs. GitHub CLI is useful when retrieving GitHub CI artifacts.

## Install

Clone the repository to use the local compositor and example.

```sh
git clone https://github.com/nathankim0/ui-comparison.git
cd ui-comparison
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install 'Pillow>=10.1'
```

For Claude Code, add the marketplace and install the plugin.

```sh
claude plugin marketplace add nathankim0/ui-comparison
claude plugin install ui-comparison@ui-comparison
```

For Codex, copy the skill from the cloned repository to your user skills directory.

```sh
mkdir -p ~/.agents/skills
cp -R skills/ui-comparison ~/.agents/skills/
```

Make Python with Pillow available in the environment used by your agent.

## Usage

In Claude Code, try `/ui-comparison:ui-comparison Compare the before and after screenshots of the checkout flow.` In Codex, use `$ui-comparison` with the image paths, a commit, or a PR.

To reproduce the sample without an agent, run this in the clone. Repeat `--before` and `--after` in the order you want their screenshots displayed.

```sh
python3 skills/ui-comparison/scripts/compose.py \
  --title 'Notification settings' \
  --before 'Original form' examples/before.png \
  --after 'Updated form' examples/after.png \
  --panel-width 390 \
  --note 'Browser demo, 390 x 570 CSS px at 2x' \
  --output comparison.png
```

## Repository layout

```text
skills/ui-comparison/    SKILL.md, capture guidance, and local PNG compositor
.claude-plugin/         Claude Code plugin and marketplace manifests
examples/               Browser demo, source captures, and comparison PNG
tests/                  Compositor checks
```

## Credits

The capture and review workflow draws on two MIT-licensed tools tested against the same demo. [Sources and attributions](ATTRIBUTIONS.md) · [Workflow decisions](skills/ui-comparison/references/conflicts.md)

## License

[MIT](LICENSE)
