%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true
%global __provides_exclude_from ^/opt/zed/
%global __requires_exclude_from ^/opt/zed/lib/

Name:           zed
Version:        1.33.0
Release:        1%{?dist}
Summary:        High-performance, multiplayer code editor
License:        GPL-3.0-or-later AND AGPL-3.0-or-later AND Apache-2.0
URL:            https://zed.dev
Source0:        https://github.com/zed-industries/zed/releases/download/v%{version}/zed-linux-x86_64.tar.gz
ExclusiveArch:  x86_64
Requires:       zed-cli = %{version}-%{release}

%description
Zed is a high-performance, multiplayer code editor. This package repackages the
upstream release tarball, including its bundled libraries.

# split like terra, so its zed-cli can't be pulled in next to ours and clash on files
%package cli
Summary:        Command-line launcher for the Zed editor
Requires:       zed = %{version}-%{release}

%description cli
The zed command, which opens files and folders in the Zed editor.

%prep
%setup -q -n zed.app

%build

%install
install -d %{buildroot}/opt/zed
cp -a bin lib libexec licenses.md %{buildroot}/opt/zed/
install -d %{buildroot}%{_bindir}
# the upstream binary updates itself unless this is set at run time
cat > %{buildroot}%{_bindir}/zed <<'EOF'
#!/bin/sh
export ZED_UPDATE_EXPLANATION="installed from repo, update with dnf."
exec /opt/zed/bin/zed "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/zed
install -Dpm 0644 share/applications/dev.zed.Zed.desktop \
    %{buildroot}%{_datadir}/applications/dev.zed.Zed.desktop
cp -a share/icons %{buildroot}%{_datadir}/

%files
/opt/zed
%{_datadir}/applications/dev.zed.Zed.desktop
%{_datadir}/icons/hicolor/*/apps/zed.png

%files cli
%{_bindir}/zed

%changelog
* Mon Dec 21 2026 github-actions - 1.33.0-1
- update to 1.33.0
  This week's release adds experimental controls for when Zed can automatically download npm packages and run npm commands. It also includes macOS Quick Look in the Project Panel, a way to open terminal output in an editor tab, support for more Mermaid diagrams in Markdown preview, and faster editing in multibuffers.

  ## Features

  ### AI

  - Added the `agent.terminal_output_limit_bytes` setting to control how much output the agent's terminal tool returns. ([#62956](https://github.com/zed-industries/zed/pull/62956); thanks [lepalepa](https://github.com/lepalepa))
  - Added the `agents sidebar: import threads` command to open the agent thread import dialog. ([#67781](https://github.com/zed-industries/zed/pull/67781); thanks [seongheum-choi](https://github.com/seongheum-choi))
  - Improved safeguards for prompts imported via `zed://agent`. Zed now collapses consecutive blank lines and requires you to scroll to the end of long prompts before sending them. ([#68235](https://github.com/zed-industries/zed/pull/68235))
  - Improved performance while inline assists stream changes that replace existing lines. ([#67832](https://github.com/zed-industries/zed/pull/67832); thanks [ptweezy](https://github.com/ptweezy))

  ### Git

  - Improved redraw performance in the Git Panel for large, fully expanded flat lists. ([#67822](https://github.com/zed-industries/zed/pull/67822); thanks [Yugveer06](https://github.com/Yugveer06))
  - Improved redraw performance in the Uncommitted Changes view with many changed files. ([#67791](https://github.com/zed-industries/zed/pull/67791))

  ### Languages

  - Added support for C4 and other previously unsupported Mermaid diagrams in Markdown preview. ([#67920](https://github.com/zed-industries/zed/pull/67920); thanks [maruschin](https://github.com/maruschin))
  - Added support for language servers choosing which completion is selected when suggestions appear. ([#67801](https://github.com/zed-industries/zed/pull/67801))
  - Improved performance in Python and other files after Jupyter kernels load. ([#67825](https://github.com/zed-industries/zed/pull/67825); thanks [ptweezy](https://github.com/ptweezy))
  - Improved rendering and refresh performance for run indicators in files with many runnable items, such as large test files. ([#67826](https://github.com/zed-industries/zed/pull/67826), [#67877](https://github.com/zed-industries/zed/pull/67877); thanks [ptweezy](https://github.com/ptweezy))
  - Improved run indicator performance in large Rust files. ([#67882](https://github.com/zed-industries/zed/pull/67882); thanks [ptweezy](https://github.com/ptweezy))
  - Improved syntax highlighting speed when opening the first file of a language. ([#67844](https://github.com/zed-industries/zed/pull/67844))

  ### Terminal

  - Added “Open Output in Editor” and “Open Selection in Editor” to the terminal context menu to open terminal output or selected text in a new editor tab. ([#67744](https://github.com/zed-industries/zed/pull/67744); thanks [joeledwardson](https://github.com/joeledwardson))
  - Improved terminal performance while a large selection is active. ([#67896](https://github.com/zed-industries/zed/pull/67896); thanks [ptweezy](https://github.com/ptweezy))

  ### macOS

  - Added Quick Look previews for local files in the Project Panel, available from the context menu or with `cmd-y`. ([#67202](https://github.com/zed-industries/zed/pull/67202); thanks [nik-makarov](https://github.com/nik-makarov))
  - Improved text layout speed. ([#67600](https://github.com/zed-industries/zed/pull/67600); thanks [mingo023](https://github.com/mingo023))

  ### Windows

  - Improved sandboxed Zed Agent terminal commands to use Git Bash when Git for Windows 2.98 or later is installed. ([#67922](https://github.com/zed-industries/zed/pull/67922))

  ### Other

  - Added experimental controls for automatic npm downloads and command execution. Configure npm rules in `experimental.permissions.resources` with `resource` set to `npm`. ([#66991](https://github.com/zed-industries/zed/pull/66991))
  - Improved editing performance in multibuffers with many excerpts from the same file. ([#67776](https://github.com/zed-industries/zed/pull/67776), [#67876](https://github.com/zed-industries/zed/pull/67876), [#67908](https://github.com/zed-industries/zed/pull/67908); thanks [ptweezy](https://github.com/ptweezy))
  - Improved performance and memory use when joining lines, holding Backspace, or making other edits that move backward through a file. ([#67907](https://github.com/zed-industries/zed/pull/67907); thanks [ptweezy](https://github.com/ptweezy))
  - Improved text rendering performance. ([#67917](https://github.com/zed-industries/zed/pull/67917))
  - Improved editor rendering performance. ([#67796](https://github.com/zed-industries/zed/pull/67796), [#67805](https://github.com/zed-industries/zed/pull/67805); thanks [ptweezy](https://github.com/ptweezy))
  - Improved rendering performance in panes with many tabs. ([#67804](https://github.com/zed-industries/zed/pull/67804); thanks [ptweezy](https://github.com/ptweezy))
  - Improved rendering performance while the buffer search bar is open. ([#67810](https://github.com/zed-industries/zed/pull/67810); thanks [ptweezy](https://github.com/ptweezy))

  ## Bug Fixes

  - Fixed a memory leak after accepting inline assists. ([#67812](https://github.com/zed-industries/zed/pull/67812); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed a memory leak from images in agent threads. ([#67824](https://github.com/zed-industries/zed/pull/67824); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed ChatGPT Subscription model discovery getting stuck after a startup network error. ([#67666](https://github.com/zed-industries/zed/pull/67666); thanks [0x12th](https://github.com/0x12th))
  - Fixed high memory usage in project search when one file has many matches. A file with more than 10,001 matches now shows only the first 10,001. ([#67720](https://github.com/zed-industries/zed/pull/67720); thanks [VectorPointer](https://github.com/VectorPointer))
  - Fixed inline Git blame marking unchanged lines as uncommitted in encodings such as Shift_JIS and Windows-1252, and on the first line of UTF-8 files committed with a byte order mark. ([#66953](https://github.com/zed-industries/zed/pull/66953); thanks [dmytrodanilenkov](https://github.com/dmytrodanilenkov))
  - Fixed pressing Enter between parentheses in C# stripping the new line's indentation and moving the cursor to the line with the closing parenthesis. ([#67754](https://github.com/zed-industries/zed/pull/67754))
  - Fixed removed projects and their language servers remaining in memory when the sidebar kept their workspace open. ([#67775](https://github.com/zed-industries/zed/pull/67775); thanks [vitaliytv](https://github.com/vitaliytv))
  - Fixed reversed right-to-left text on Windows, including when styling splits the text into multiple runs. ([#67281](https://github.com/zed-industries/zed/pull/67281); thanks [zvikara](https://github.com/zvikara))
  - Fixed Rust doc test run indicators running another item's test. ([#67882](https://github.com/zed-industries/zed/pull/67882); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed SSH remotes failing with “Client exited with exit_code 0” when the SSH server reports exit status 0 for failed commands, as Tailscale SSH can on macOS. ([#67751](https://github.com/zed-industries/zed/pull/67751); thanks [MarvinJWendt](https://github.com/MarvinJWendt))
  - Fixed the active input method conversion segment not being highlighted and the cursor not following it on Wayland. ([#67417](https://github.com/zed-industries/zed/pull/67417); thanks [metintlhclk](https://github.com/metintlhclk))
  - Fixed the diff hunk Stage/Restore toolbar covering the line being edited. ([#67752](https://github.com/zed-industries/zed/pull/67752))
  - Fixed the Git Panel and its project staying in memory after closing their window. ([#67817](https://github.com/zed-industries/zed/pull/67817); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed VS Code launch configurations being ignored when fields such as `compounds` contain trailing commas. ([#66816](https://github.com/zed-industries/zed/pull/66816); thanks [IbrahimKhan12](https://github.com/IbrahimKhan12))
  - Fixed windows on macOS sometimes no longer updating after an external display woke from sleep or reconnected. ([#67878](https://github.com/zed-industries/zed/pull/67878))
  - Fixed a crash when Tailwind language server settings were set to a non-object value. ([#68028](https://github.com/zed-industries/zed/pull/68028); thanks [yashwanth1208](https://github.com/yashwanth1208))
  - Fixed a crash when inserting and removing a quotation mark before consecutive escape sequences in JSON files. ([#68294](https://github.com/zed-industries/zed/pull/68294))
  - Fixed a memory leak from status notifications. ([#67818](https://github.com/zed-industries/zed/pull/67818); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed a memory leak when closing a window with the `git: view commit` picker open. ([#67813](https://github.com/zed-industries/zed/pull/67813); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed agent thread search matching hidden Markdown link destinations. ([#67354](https://github.com/zed-industries/zed/pull/67354); thanks [lazerg](https://github.com/lazerg))
  - Fixed extra indentation when pasting lines whose first line is blank. ([#61894](https://github.com/zed-industries/zed/pull/61894); thanks [IbrahimKhan12](https://github.com/IbrahimKhan12))
  - Fixed Git Graph references remaining collapsed when the Refs column has room for more labels. ([#66932](https://github.com/zed-industries/zed/pull/66932); thanks [manavkdubey](https://github.com/manavkdubey))
  - Fixed Git Panel list shortcuts interfering with typing in the commit message model picker and embedded branch search. ([#67695](https://github.com/zed-industries/zed/pull/67695); thanks [Yugveer06](https://github.com/Yugveer06))
  - Fixed invalid window handle errors when closing windows on Windows. ([#67847](https://github.com/zed-industries/zed/pull/67847))
  - Fixed long number field values overflowing and hiding their trailing digits. ([#60933](https://github.com/zed-industries/zed/pull/60933); thanks [saberoueslati](https://github.com/saberoueslati))
  - Fixed Markdown preview tables, alert quotes, and code-block controls using colors from the editor theme instead of the selected preview theme. ([#67779](https://github.com/zed-industries/zed/pull/67779); thanks [Yugveer06](https://github.com/Yugveer06))
  - Fixed MCP tool calls not notifying the server when they time out. ([#67919](https://github.com/zed-industries/zed/pull/67919); thanks [zaidrain06](https://github.com/zaidrain06))
  - Fixed Mermaid diagram code not being selectable in Markdown preview and an invisible character being copied with selections that span a diagram. ([#67816](https://github.com/zed-industries/zed/pull/67816); thanks [Tahinli](https://github.com/Tahinli))
  - Fixed multi-word snippet completion ranking so exact matches appear first. ([#67774](https://github.com/zed-industries/zed/pull/67774); thanks [weirane](https://github.com/weirane))
  - Fixed project search not using selected text from the left side of a split Git diff. ([#67732](https://github.com/zed-industries/zed/pull/67732); thanks [yumosx](https://github.com/yumosx))
  - Fixed Pyrefly starting for Python files when `...` is used in the `language_servers` setting. ([#67748](https://github.com/zed-industries/zed/pull/67748); thanks [lingyaochu](https://github.com/lingyaochu))
  - Fixed `tab` not returning focus to the editor from buffer search. ([#67767](https://github.com/zed-industries/zed/pull/67767); thanks [IbrahimKhan12](https://github.com/IbrahimKhan12))
  - Fixed `tab switcher: open in active pane` filtering out results when the same file was open in a multibuffer and the cursor was on one of its excerpts. ([#67464](https://github.com/zed-industries/zed/pull/67464))
  - Fixed text from macOS dead keys and input methods being inserted at the previous cursor position after clicking elsewhere. ([#67975](https://github.com/zed-industries/zed/pull/67975); thanks [smitbarmase](https://github.com/smitbarmase) for earlier work)
  - Fixed the `editor: cut` command leaving the final line behind when cutting the whole line. ([#67248](https://github.com/zed-industries/zed/pull/67248); thanks [lucytang1](https://github.com/lucytang1))
  - Fixed the editor scrollbar staying visible in auto mode when a cursor was off-screen and cursor markers were turned off. ([#67795](https://github.com/zed-industries/zed/pull/67795))
  - Fixed the outline modal previewing items on hover. ([#67784](https://github.com/zed-industries/zed/pull/67784))
  - Fixed the toolbar code actions menu jumping to the top-left of the window when it didn't fit beside its button. ([#67866](https://github.com/zed-industries/zed/pull/67866), [#67870](https://github.com/zed-industries/zed/pull/67870); thanks [Yugveer06](https://github.com/Yugveer06))
  - Fixed Windows mouse wheel scroll settings not applying until Zed was restarted. ([#67871](https://github.com/zed-industries/zed/pull/67871); thanks [Yugveer06](https://github.com/Yugveer06))
  - Fixed `Zed.exe <path>` on Windows saving `cli_default_open_behavior` without asking. ([#67827](https://github.com/zed-industries/zed/pull/67827); thanks [Karthik-beta](https://github.com/Karthik-beta))

  ## Breaking Changes and Notices

  - Added loading limits for images referenced by file path or URL: 128 MiB for local files and 32 MiB for remote images. Remote downloads time out after 60 seconds. ([#68008](https://github.com/zed-industries/zed/pull/68008), [#68029](https://github.com/zed-industries/zed/pull/68029))
  - Removed the retired GPT-4, GPT-5, GPT-5 Mini, GPT-5 Nano, and o3 models from the OpenAI provider's built-in model list. ([#68107](https://github.com/zed-industries/zed/pull/68107))
* Fri Dec 11 2026 roworu - 1.32.0-3
- move /usr/bin/zed to a zed-cli subpackage to stop file clash with terra's zed-cli
* Fri Dec 11 2026 roworu - 1.32.0-2
- disable the built-in updater with a ZED_UPDATE_EXPLANATION wrapper
* Thu Dec 10 2026 github-actions - 1.32.0-1
- update to 1.32.0
  This week's release includes a quick way to compare new themes with your current one as you browse the theme picker, a way to switch between staged and unstaged changes in a single-file Git diff, and performance improvements across the app, from more responsive editing and rendering to lower memory use in large projects.
  
  ## Features
  
  ### Git
  
  - Improved single-file diffs opened from the Git Panel to show staged or unstaged changes based on the selected section. The diff toolbar now has a picker for switching between uncommitted, unstaged, and staged changes without opening a new tab. ([#61507](https://github.com/zed-industries/zed/pull/61507), [#67661](https://github.com/zed-industries/zed/pull/67661); thanks [ApplY3D](https://github.com/ApplY3D))
  - Improved scrolling performance with the Git blame gutter visible. ([#67574](https://github.com/zed-industries/zed/pull/67574); thanks [ptweezy](https://github.com/ptweezy))
  
  ### Collaboration
  
  - Improved performance when viewing a screen share on macOS. ([#67568](https://github.com/zed-industries/zed/pull/67568); thanks [ptweezy](https://github.com/ptweezy))
  
  ### Remote Development
  
  - Improved memory usage after closing files in remote projects. ([#67440](https://github.com/zed-industries/zed/pull/67440); thanks [ptweezy](https://github.com/ptweezy))
  
  ### macOS
  
  - Improved input latency on macOS 14 and later. ([#67486](https://github.com/zed-industries/zed/pull/67486))
  
  ### Windows
  
  - Improved terminal shell discovery for MSIX PowerShell installations. ([#66687](https://github.com/zed-industries/zed/pull/66687); thanks [bconnell](https://github.com/bconnell))
  
  ### Other
  
  - Added the ability to hold `alt` or press and hold the Compare button in `theme selector: toggle` and `icon theme selector: toggle` to compare the highlighted theme with your active theme. ([#66930](https://github.com/zed-industries/zed/pull/66930))
  - Improved agent and terminal thread alerts to use native system notifications instead of custom popups. ([#66287](https://github.com/zed-industries/zed/pull/66287))
  - Improved editor performance with many cursors, including when editing JSX and TSX files. ([#67508](https://github.com/zed-industries/zed/pull/67508), [#67549](https://github.com/zed-industries/zed/pull/67549), [#67559](https://github.com/zed-industries/zed/pull/67559); thanks [RemcoSmitsDev](https://github.com/RemcoSmitsDev))
  - Improved rendering performance in views such as the Project Panel and Agent Panel. ([#67446](https://github.com/zed-industries/zed/pull/67446))
  - Improved rendering performance for auto-height editors. ([#67224](https://github.com/zed-industries/zed/pull/67224))
  - Improved editor rendering performance by reusing display snapshots. ([#67612](https://github.com/zed-industries/zed/pull/67612), [#67673](https://github.com/zed-industries/zed/pull/67673); thanks [RemcoSmitsDev](https://github.com/RemcoSmitsDev))
  - Improved responsiveness in large multibuffers such as project search results. ([#67584](https://github.com/zed-industries/zed/pull/67584), [#67593](https://github.com/zed-industries/zed/pull/67593); thanks [RemcoSmitsDev](https://github.com/RemcoSmitsDev))
  - Improved responsiveness during heavy filesystem activity. ([#67293](https://github.com/zed-industries/zed/pull/67293); thanks [RemcoSmitsDev](https://github.com/RemcoSmitsDev))
  - Improved memory usage in projects with many files. ([#67572](https://github.com/zed-industries/zed/pull/67572); thanks [ptweezy](https://github.com/ptweezy))
  - Improved performance when sorting lines case-insensitively or by length. ([#67570](https://github.com/zed-industries/zed/pull/67570); thanks [ptweezy](https://github.com/ptweezy))
  
  ## Bug Fixes
  
  - Fixed GPU memory leaks when displaying animated GIFs or large images, or when closing image viewer tabs and windows. ([#67659](https://github.com/zed-industries/zed/pull/67659))
  - Fixed Zed failing to open a window after a newer version migrated its database. If the database is incompatible, Zed opens with temporary workspace state and prompts you to update. ([#67494](https://github.com/zed-industries/zed/pull/67494); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed programs launched from Zed hanging when they crash on macOS. ([#67378](https://github.com/zed-industries/zed/pull/67378); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed agent terminal permission prompts hiding Allow and Deny for long commands or output. ([#67514](https://github.com/zed-industries/zed/pull/67514); thanks [Chukwuebuka-2003](https://github.com/Chukwuebuka-2003))
  - Fixed replace-next and replace-all doing nothing when the editor retained focus during buffer search. Also fixed search commands in the terminal panel targeting the editor and `enter` not selecting the next terminal match in Vim mode. ([#67470](https://github.com/zed-industries/zed/pull/67470); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed Go to Definition jumping to the wrong symbol when a word was selected. ([#67513](https://github.com/zed-industries/zed/pull/67513); thanks [Zhattis4](https://github.com/Zhattis4))
  - Fixed Zed opening next to its pinned taskbar icon on Windows instead of grouping under it. ([#67860](https://github.com/zed-industries/zed/pull/67860))
  - Fixed certain named pipes in a project stalling agent threads and Git scans. ([#67356](https://github.com/zed-industries/zed/pull/67356))
  - Fixed Dev Containers failing to start when a feature option in `devcontainer.json` was an array, number, `null`, or object. ([#64025](https://github.com/zed-industries/zed/pull/64025); thanks [harshaygadekar](https://github.com/harshaygadekar))
  - Fixed Dev Containers ignoring `readonly` on bind mounts. Existing containers need to be removed and recreated to pick up the corrected mounts. ([#66071](https://github.com/zed-industries/zed/pull/66071); thanks [masonliiu](https://github.com/masonliiu))
  - Fixed Dev Container uploads failing when the remote user included a group or had no group of the same name, when a Podman remote user's UID wasn't updated, or when the container lacked `CAP_CHOWN`. ([#67492](https://github.com/zed-industries/zed/pull/67492), [#67528](https://github.com/zed-industries/zed/pull/67528); thanks [blue42u](https://github.com/blue42u))
  - Fixed switching Git worktrees failing with `Remote server exited with status 15` when a project was open in a Dev Container. ([#63613](https://github.com/zed-industries/zed/pull/63613); thanks [senid231](https://github.com/senid231))
  - Fixed Python debugging with debugpy in Dev Containers. ([#65778](https://github.com/zed-industries/zed/pull/65778); thanks [cadmi](https://github.com/cadmi))
  - Fixed Dev Container feature installs failing with Podman on SELinux-enabled systems. ([#58500](https://github.com/zed-industries/zed/pull/58500); thanks [KyleBarton](https://github.com/KyleBarton))
  - Fixed quoted arguments in `postStartCommand` in `devcontainer.json` being parsed incorrectly. ([#62271](https://github.com/zed-industries/zed/pull/62271); thanks [voedipus](https://github.com/voedipus))
  - Fixed Dev Container `${localEnv:...}` variables resolving to empty strings when the shell environment couldn't be loaded. ([#66581](https://github.com/zed-industries/zed/pull/66581); thanks [michele-xilo](https://github.com/michele-xilo))
  - Fixed Dev Container feature installs receiving an empty username when the image used its default root user. ([#67608](https://github.com/zed-industries/zed/pull/67608); thanks [Aaravkhanal](https://github.com/Aaravkhanal))
  - Fixed input lag in Uncommitted Changes when many files changed. ([#67638](https://github.com/zed-industries/zed/pull/67638))
  - Fixed project settings, tasks, and debug scenarios not loading on Windows when a trusted folder's saved local drive path differed only in ASCII letter casing. ([#67078](https://github.com/zed-industries/zed/pull/67078); thanks [karthik-258-code](https://github.com/karthik-258-code))
  - Fixed project-external files missing from Agent Panel `@file` search results. ([#67737](https://github.com/zed-industries/zed/pull/67737); thanks [Parth2684](https://github.com/Parth2684))
  - Fixed opening absolute paths outside the workspace from the file finder on Windows when connected to WSL or another Unix remote. ([#67739](https://github.com/zed-industries/zed/pull/67739); thanks [ayanamist](https://github.com/ayanamist))
  - Fixed settings profiles applying before confirmation when Preview was off. ([#67511](https://github.com/zed-industries/zed/pull/67511); thanks [karleone](https://github.com/karleone))
  - Fixed a crash when deleting the first keybinding in keymap files with CRLF line endings or trailing commas. ([#67581](https://github.com/zed-industries/zed/pull/67581); thanks [zennnnnnn11](https://github.com/zennnnnnn11))
  - Fixed color emoji and symbol fonts other than Noto Color Emoji and Apple Color Emoji rendering as monochrome or blank on Linux and macOS. ([#67539](https://github.com/zed-industries/zed/pull/67539); thanks [hexadecimal233](https://github.com/hexadecimal233))
  - Fixed notification and call sounds keeping the audio stream open and preventing idle sleep on macOS. ([#67705](https://github.com/zed-industries/zed/pull/67705); thanks [reld](https://github.com/reld))
  - Fixed direct Gemini API requests failing when responses included citation metadata without citation sources. ([#67474](https://github.com/zed-industries/zed/pull/67474))
  - Fixed OpenRouter requests failing when `data_collection` was set to `"disallow"`. ([#67624](https://github.com/zed-industries/zed/pull/67624); thanks [Yugveer06](https://github.com/Yugveer06))
  - Fixed subagent cards still showing an error after a successful retry. ([#67156](https://github.com/zed-industries/zed/pull/67156); thanks [ManasDasri](https://github.com/ManasDasri))
  - Fixed truncated or missing “Always for … commands” entries in the Agent Panel terminal permission menu for commands containing non-ASCII characters. ([#67592](https://github.com/zed-industries/zed/pull/67592); thanks [zennnnnnn11](https://github.com/zennnnnnn11))
  - Fixed inlay hints duplicating when a language server restarted. ([#67265](https://github.com/zed-industries/zed/pull/67265))
  - Fixed language server requests failing for open files after their worktree root was moved outside Zed. ([#67329](https://github.com/zed-industries/zed/pull/67329); thanks [ManasDasri](https://github.com/ManasDasri))
  - Fixed an empty call hierarchy popup repeatedly sending requests after language server progress completed. ([#67266](https://github.com/zed-industries/zed/pull/67266))
  - Fixed Organize Imports ignoring indentation settings when using vtsls. ([#67428](https://github.com/zed-industries/zed/pull/67428); thanks [cleissonom](https://github.com/cleissonom))
  - Fixed a memory leak when language extensions were updated or uninstalled. ([#67573](https://github.com/zed-industries/zed/pull/67573); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed the Git Panel reporting unrelated Git failures as dubious ownership and not refreshing after Trust Directory. ([#67538](https://github.com/zed-industries/zed/pull/67538))
  - Fixed the Git Panel hiding its tab bar when the commit editor was expanded. ([#67632](https://github.com/zed-industries/zed/pull/67632))
  - Fixed the Git Panel going blank when pressing `alt-shift-escape` while the commit editor was collapsed. ([#67692](https://github.com/zed-industries/zed/pull/67692); thanks [lingyaochu](https://github.com/lingyaochu))
  - Fixed a bug where opening diffs for multiple Git Panel entries could show staged changes for unstaged entries or vice versa. ([#67661](https://github.com/zed-industries/zed/pull/67661); thanks [ApplY3D](https://github.com/ApplY3D))
  - Fixed GitLab merge request links missing from the blame popover for commits with a body. ([#67626](https://github.com/zed-industries/zed/pull/67626); thanks [krrprnv](https://github.com/krrprnv))
  - Fixed Chrome and Microsoft Edge shutting down when a browser debug target exited. ([#67657](https://github.com/zed-industries/zed/pull/67657))
  - Fixed `shift-escape` not closing the Git and Debug panels in the JetBrains keymap. ([#67555](https://github.com/zed-industries/zed/pull/67555); thanks [jtaub](https://github.com/jtaub))
  - Fixed Vim's yank highlight not showing when yanking in characterwise visual mode. ([#67158](https://github.com/zed-industries/zed/pull/67158); thanks [corthx](https://github.com/corthx))
  - Fixed search within a selection missing matches on the selected lines in Vim visual line mode. ([#67394](https://github.com/zed-industries/zed/pull/67394); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed `file_finder.skip_focus_for_active_in_search` not skipping the active file when searching by directory with `project_panel.hide_root` enabled. ([#67393](https://github.com/zed-industries/zed/pull/67393); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed project search query text not lining up with the Include and Exclude filters, and removed extra left padding from search and replace inputs. ([#67493](https://github.com/zed-industries/zed/pull/67493); thanks [kitakitaaura](https://github.com/kitakitaaura))
  - Fixed terminal text jitter when resizing the panel. ([#67607](https://github.com/zed-industries/zed/pull/67607); thanks [Parth2684](https://github.com/Parth2684))
  - Fixed terminal text drawing one column too far left after a tab moved the cursor over it. ([#67471](https://github.com/zed-industries/zed/pull/67471); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed triple-clicking a line in a rendered Markdown code block selecting the whole block instead of one line. ([#67392](https://github.com/zed-industries/zed/pull/67392); thanks [ptweezy](https://github.com/ptweezy))
  - Fixed `# sql` comments not highlighting SQL in the first statement of a Python block. ([#67625](https://github.com/zed-industries/zed/pull/67625); thanks [Yugveer06](https://github.com/Yugveer06))
  - Fixed updating or deleting deeply nested short keys in JSON settings files. ([#67678](https://github.com/zed-industries/zed/pull/67678); thanks [zennnnnnn11](https://github.com/zennnnnnn11))
  - Fixed `outline_panel.expand_outlines_with_depth` not taking effect at startup until switching tabs. ([#67516](https://github.com/zed-industries/zed/pull/67516); thanks [Chukwuebuka-2003](https://github.com/Chukwuebuka-2003))
  - Fixed blank space in place of a directory icon or chevron in the Outline Panel when `outline_panel.file_icons` was enabled and `outline_panel.folder_indicator` was set to `"icon"` or `"chevron"`. ([#67500](https://github.com/zed-industries/zed/pull/67500))
  - Fixed file drops landing in the wrong place on X11 with display scaling. ([#66866](https://github.com/zed-industries/zed/pull/66866); thanks [akramcodez](https://github.com/akramcodez))
  - Fixed the Linux window resize cursor not matching the draggable area. ([#67630](https://github.com/zed-industries/zed/pull/67630); thanks [lucytang1](https://github.com/lucytang1))
  - Fixed the macOS window tab strip showing only one tab after restarting Zed with merged windows. ([#66556](https://github.com/zed-industries/zed/pull/66556); thanks [akramcodez](https://github.com/akramcodez))
  - Fixed an unwanted system border around pop-up windows on Windows 11. ([#66680](https://github.com/zed-industries/zed/pull/66680); thanks [brunocordioli072](https://github.com/brunocordioli072))
* Sat Dec 05 2026 roworu - 1.31.0-1
- initial package from upstream release tarball
