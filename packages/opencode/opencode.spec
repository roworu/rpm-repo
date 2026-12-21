%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true

Name:           opencode
Version:        2.6.6
Release:        1%{?dist}
Summary:        Open source AI coding agent for the terminal
License:        MIT
URL:            https://opencode.ai
Source0:        https://github.com/anomalyco/opencode/releases/download/v%{version}/opencode-linux-x64.tar.gz
ExclusiveArch:  x86_64

%description
opencode is an open source coding agent. This package repackages the upstream
release binary.

%prep
%setup -q -c

%build

%install
install -Dpm 0755 opencode %{buildroot}%{_bindir}/opencode

%files
%{_bindir}/opencode

%changelog
* Mon Dec 21 2026 github-actions - 2.6.6-1
- update to 2.6.6
  ### Highlights

  - **GUI plugins on Web and remote servers**: Experimental GUI plugins now work in OpenCode Web and with remote servers in Desktop, isolated per server while your host server's plugins stay loaded. ([#73679](https://github.com/anomalyco/opencode/pull/73679), [#73713](https://github.com/anomalyco/opencode/pull/73713))
  - **Refined sidebar headers and grouping**: Collapsible **Pinned** and **Projects** headers, indented rows with a subtle guide rail, cleaner headers without inline chevrons, and **Show on row** shortened to **Show**. ([#73717](https://github.com/anomalyco/opencode/pull/73717))
  - **Infinite scroll in the Media panel**: Browse large sessions in one continuous list instead of clicking Newer and Older. Pages load as you scroll and stay cached when you scroll back up. ([#73639](https://github.com/anomalyco/opencode/pull/73639))

  ### Core

  #### Improvements

  - Add optional `include=files` and conditional `revision` query parameters to `GET /api/plugin/gui` (plus `files` and `filesError` fields and updated `@opencode/client` bindings) so remote and Web clients fetch GUI plugin bundles once with extension, symlink, and size checks (512 files / 2 MiB per file / 16 MiB total) and skip re-downloading unchanged bundles. ([#73679](https://github.com/anomalyco/opencode/pull/73679))

  ### Desktop

  #### Improvements

  - Run third-party experimental GUI plugins in OpenCode Web and against remote `opencode serve` instances in Desktop, scoping discovery, secrets, live refreshes, and reconnect resyncs to each server while keeping your host server's plugins loaded across server switches, preserving `local` access for host-server plugins, and filtering **Settings → Extensions → Plugins** to the selected server. ([#73679](https://github.com/anomalyco/opencode/pull/73679), [#73713](https://github.com/anomalyco/opencode/pull/73713))
  - Replace the **Media** panel's 24-item **Newer** / **Older** pagination with infinite scroll and windowed thumbnails, loading 48 files at a time and keeping loaded pages cached as you scroll back up. ([#73639](https://github.com/anomalyco/opencode/pull/73639))
  - Refine sidebar section headers and project grouping: add collapsible **Pinned** and **Projects** headers, indent rows with a subtle vertical guide rail under grouped headers, remove inline chevrons and project-badge dimming, match header height and spacing to session rows so toggling grouping does not jump, restore hover highlights, move **List options** onto the first automatic section header in **Recent** sort instead of a permanent **Sessions** header, and rename **Show on row** to **Show**. ([#73717](https://github.com/anomalyco/opencode/pull/73717))
  - Enable SVG `<text>` rendering inside the desktop image cache with pre-validated default fonts. ([#73632](https://github.com/anomalyco/opencode/pull/73632))
  - Speed up Desktop startup by streaming initial project and active-session lists off the UI thread, seeding pre-baked metadata for built-in plugins instead of booting them on launch, settling updater release-notes checks natively when nothing needs to be shown, reading a pre-merged default theme payload without scanning the full bundled catalog, and compiling secondary disk-plugin modules on demand with fewer filesystem scans. ([#73704](https://github.com/anomalyco/opencode/pull/73704), [#73705](https://github.com/anomalyco/opencode/pull/73705), [#73714](https://github.com/anomalyco/opencode/pull/73714), [#73746](https://github.com/anomalyco/opencode/pull/73746))
  - Speed up scrolling, side-pane resizing, and rendering across the timeline, viewers, sidebar, and panel menus—including at fractional display scaling—with GPU-accelerated scroll updates that stay active while a sticky timeline header is pinned, offscreen paint culling, lighter side-pane motion, partial redraws for looping animations, precompiled Metal pipelines on macOS, cached text and code-block rendering, compact glyph runs, leaner text and plugin-boot allocations, and a fluid **Context** panel layout. ([#73658](https://github.com/anomalyco/opencode/pull/73658), [#73668](https://github.com/anomalyco/opencode/pull/73668), [#73671](https://github.com/anomalyco/opencode/pull/73671), [#73680](https://github.com/anomalyco/opencode/pull/73680), [#73718](https://github.com/anomalyco/opencode/pull/73718), [#73726](https://github.com/anomalyco/opencode/pull/73726), [#73727](https://github.com/anomalyco/opencode/pull/73727), [#73737](https://github.com/anomalyco/opencode/pull/73737))
  - Lower idle and background CPU and GPU usage by releasing GPU resources when minimized or closed, pausing hidden server-health and automations polling, skipping streaming wakes for hidden, covered, minimized, or sleeping sibling windows, lowering idle polling for settled browser tabs, and sharing a single event-driven poller across remote-browser tunnels removing idle keepalive pings on loopback MCP App streams and 4 Hz polling on paused file previews, skipping unchanged remote cookie-mirror diffs, replacing 10 Hz polling on plugin-embedded web views with event-driven waits, retiring the idle storage JSON writer thread (skipping temporary DOM builds for smaller storage writes), and sharing cached/revalidated HTTP response bodies instead of cloning them. ([#73688](https://github.com/anomalyco/opencode/pull/73688), [#73690](https://github.com/anomalyco/opencode/pull/73690), [#73696](https://github.com/anomalyco/opencode/pull/73696), [#73709](https://github.com/anomalyco/opencode/pull/73709), [#73721](https://github.com/anomalyco/opencode/pull/73721), [#73724](https://github.com/anomalyco/opencode/pull/73724), [#73732](https://github.com/anomalyco/opencode/pull/73732), [#73740](https://github.com/anomalyco/opencode/pull/73740), [#73741](https://github.com/anomalyco/opencode/pull/73741), [#73748](https://github.com/anomalyco/opencode/pull/73748), [#73749](https://github.com/anomalyco/opencode/pull/73749), [#73744](https://github.com/anomalyco/opencode/pull/73744), [#73752](https://github.com/anomalyco/opencode/pull/73752))
  - Speed up sidebar navigation and tab switching by skipping offscreen sidebar sections, redundant closed-project and theme scans, and unnecessary tab-order copies, caching tab-strip session state and per-tab metadata across switches, deduplicating project worktrees faster, rendering only the newest screenful first when opening an unvisited session tab while older messages load in the background, and reducing row-height cache churn so switching between long sessions or viewing timelines in split panes and alternate reading widths avoids repeatedly decompressing full messages. ([#73683](https://github.com/anomalyco/opencode/pull/73683), [#73686](https://github.com/anomalyco/opencode/pull/73686), [#73687](https://github.com/anomalyco/opencode/pull/73687), [#73710](https://github.com/anomalyco/opencode/pull/73710), [#73715](https://github.com/anomalyco/opencode/pull/73715), [#73723](https://github.com/anomalyco/opencode/pull/73723), [#73733](https://github.com/anomalyco/opencode/pull/73733))
  - Keep the composer and interactive views responsive by preserving the composer across empty draft switches, revealing the **Default** effort button on hover without rebuilding it, caching unchanged plain-text prompts, skipping work for closed overlays, dropping redundant hover-transition allocations, and avoiding duplicate renders when plugin panels and views first mount or change dependencies. ([#73689](https://github.com/anomalyco/opencode/pull/73689), [#73707](https://github.com/anomalyco/opencode/pull/73707), [#73728](https://github.com/anomalyco/opencode/pull/73728), [#73729](https://github.com/anomalyco/opencode/pull/73729))
  - Reduce live session and streaming overhead by coalescing interleaved tool-progress updates across sessions and skipping parent-session redraws for child tool progress, formatting streaming Markdown tables incrementally by reusing settled rows and verified prefixes, tracking media flags, table widths, and reasoning headings without full rescans, detecting reply heading levels without reparsing full Markdown, keeping prefix caching active when math syntax appears only inside code blocks, skipping ANSI stripping on collapsed execute calls, and accelerating JSON string decoding on ARM64. ([#73660](https://github.com/anomalyco/opencode/pull/73660), [#73681](https://github.com/anomalyco/opencode/pull/73681), [#73697](https://github.com/anomalyco/opencode/pull/73697), [#73698](https://github.com/anomalyco/opencode/pull/73698), [#73700](https://github.com/anomalyco/opencode/pull/73700), [#73701](https://github.com/anomalyco/opencode/pull/73701), [#73720](https://github.com/anomalyco/opencode/pull/73720), [#73731](https://github.com/anomalyco/opencode/pull/73731))

  #### Bug fixes

  - Fix a crash when rendering compact glyphs after idle shadow-buffer trimming. ([#73682](https://github.com/anomalyco/opencode/pull/73682))
  - Sharpen text and fix smeared bold text in OpenCode Web by removing double-gamma correction on browser-rendered glyphs on Windows and Linux, re-enabling TrueType font hinting, and enabling WebGPU dual-source blending when supported. ([#73727](https://github.com/anomalyco/opencode/pull/73727))
  - Expose bold **PingFang** weights on macOS (supporting PingFang variation tables) so bold Chinese text renders with the right weight. ([#73737](https://github.com/anomalyco/opencode/pull/73737))
  - Render stock inverted (XOR) cursors on Windows with a contrasting halo so they stay visible against dark and light backgrounds. ([#73737](https://github.com/anomalyco/opencode/pull/73737))
  - Add native KDE Wallet support for importing Chromium and Electron browser cookies on Linux, reporting missing or invalid encryption keys instead of failing silently. ([#73670](https://github.com/anomalyco/opencode/pull/73670))
  - Clear the saved reading position when returning to the bottom of a timeline or replacing evicted history, so switching back to a session no longer jumps up to an old spot. ([#73638](https://github.com/anomalyco/opencode/pull/73638))
  - Fix uploading a project icon by clicking or dropping an image in **Project Settings** on OpenCode Web. ([#73630](https://github.com/anomalyco/opencode/pull/73630))
  - Stop truncating the active sidebar session title early at rest in **Manual** sort when the close button is hidden. ([#73627](https://github.com/anomalyco/opencode/pull/73627))
  - Keep sidebar session title weight steady on selection so selecting a row no longer shifts its text horizontally. ([#73717](https://github.com/anomalyco/opencode/pull/73717))
  - Smooth high-resolution mouse-wheel scrolling on Linux X11 and Wayland. ([#73680](https://github.com/anomalyco/opencode/pull/73680))
  - Keep macOS Core Animation caret offload disabled by default and out of fullscreen, and keep lost focus on the modal container in OpenCode Web. ([#73680](https://github.com/anomalyco/opencode/pull/73680))
  - Defer within-app promised-file drag writes on Linux until a drop is accepted. ([#73632](https://github.com/anomalyco/opencode/pull/73632))
  - Scope the OpenCode Web split-loader state to the active hook to avoid stale-loader conflicts, and preserve in-flight enter animations when a hold is extended. ([#73668](https://github.com/anomalyco/opencode/pull/73668))
* Thu Dec 10 2026 github-actions - 2.5.1-1
- update to 2.5.1
  ### Highlights

  - **Faster desktop tab strip**: The titlebar tab strip no longer does work per tab for every other tab, so windows with many open tabs stay responsive. ([#69411](https://github.com/anomalyco/opencode/pull/69411))
  - **Model picker follows other clients**: The composer's model and agent pickers update when another client changes the session's model or agent. ([#69482](https://github.com/anomalyco/opencode/pull/69482))

  ### Core

  #### Improvements

  - Report Claude Agent plan limits as quota errors with their reset time instead of retrying them. ([#69369](https://github.com/anomalyco/opencode/pull/69369))
  - Keep MCP Apps `ui://` resources out of the model's resource list. ([#69443](https://github.com/anomalyco/opencode/pull/69443))

  #### Bug fixes

  - Finish OpenAI structured refusals as a content-filter result, so a refused step shows "Provider blocked the response" instead of ending as normal text. ([#69281](https://github.com/anomalyco/opencode/pull/69281))
  - Record interrupted Code Mode sub-calls separately from errors, and repair top-level calls against Code Mode's input schema. ([#68000](https://github.com/anomalyco/opencode/pull/68000), [#69414](https://github.com/anomalyco/opencode/pull/69414))
  - Retry the blob hash migration on the next start after a temporary file read error instead of dropping the file. ([#69195](https://github.com/anomalyco/opencode/pull/69195))
  - Only send a string `provider` setting to OpenAI-compatible hosts. ([#69248](https://github.com/anomalyco/opencode/pull/69248))
  - Fail cleanly on Windows when a `.cmd` or `.bat` command gets an argument with a line break (cross-spawn 7.1.2). ([#68515](https://github.com/anomalyco/opencode/pull/68515))

  ### TUI

  #### Bug fixes

  - Cut reverts at the reverted message's place, so queued and steered prompts after it stay correct. ([#68219](https://github.com/anomalyco/opencode/pull/68219))

  ### Desktop

  #### Bug fixes

  - Cut reverts at the reverted message's place, so queued and steered prompts after it stay correct. ([#68219](https://github.com/anomalyco/opencode/pull/68219))
* Tue Dec 08 2026 github-actions - 2.4.6-1
- update to 2.4.6

* Sat Dec 05 2026 roworu - 2.4.5-1
- initial package from upstream release binary
