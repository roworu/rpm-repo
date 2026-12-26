%global debug_package %{nil}
%global _build_id_links none
# the binary embeds its runtime, stripping corrupts it
%global __strip /bin/true
%global __provides_exclude_from ^/opt/pi/
%global __requires_exclude_from ^/opt/pi/

Name:           pi
Version:        1.12.0
Release:        1%{?dist}
Summary:        Terminal coding agent with read, bash, edit and write tools
License:        MIT
URL:            https://github.com/earendil-works/pi
Source0:        https://github.com/earendil-works/pi/releases/download/v%{version}/pi-linux-x64.tar.gz
ExclusiveArch:  x86_64
# both ship /usr/bin/pi
Conflicts:      pi-coding-agent

%description
pi is a coding agent for the terminal. This package repackages the upstream
release binary with the files it loads at runtime. Fedora ships an older
version as pi-coding-agent.

%prep
%setup -q -n pi

%build

%install
install -d %{buildroot}/opt/pi
cp -a . %{buildroot}/opt/pi/
install -d %{buildroot}%{_bindir}
ln -s /opt/pi/pi %{buildroot}%{_bindir}/pi

%files
/opt/pi
%{_bindir}/pi

%changelog
* Sat Dec 26 2026 github-actions - 1.12.0-1
- update to 1.12.0
  ### Changed

  - Changed the Radius MCP install description
  - Changed the Google AI Ultra plan's expired sign-in and sign-in errors to say "Please sign in again" instead of "Run /login to sign in again"

  ### Fixed

  - Fixed a moderate ReDoS in version range parsing by updating `semver` to 7.8.6 ([GHSA-rfgr-cjwv-66j6](https://github.com/advisories/GHSA-rfgr-cjwv-66j6))
  - Fixed the `bash` tool's timeout message for a shell that had already exited counting the shell's run time from after the setup that follows `spawn()` instead of from when `spawn()` returned, so slow setup made a shell that ran `sleep 0.2` report "exited with code 3 after 0 seconds" ([#11613](https://github.com/earendil-works/pi/issues/11613))
* Mon Dec 21 2026 github-actions - 1.10.0-1
- update to 1.10.0
  ### New Features

  - **GPT-6.3 Astra**: available on the `openai` and `openai-codex` providers. See [Providers](https://github.com/earendil-works/pi/blob/v1.10.0/packages/coding-agent/docs/providers.md).
  - **llama.cpp thinking levels from the chat template**: models whose template reports effort levels offer exactly those in `/thinking` (Qwen3.8: `low`, `medium`, `xhigh`), and a level turns thinking on even where the server sets `reasoning = off`. See [Thinking levels](https://github.com/earendil-works/pi/blob/v1.10.0/packages/coding-agent/docs/llama-cpp.md#thinking-levels).
  - **Faster rendering of long transcripts**: regular mode reuses unchanged rows above the screen, so a frame of a 50,000-line transcript takes about 8 ms instead of 57 ms, and wrapping non-ASCII text such as Cyrillic is about 8 times faster.

  ### Breaking Changes

  - The `codemode` tool's `reachesTools` returns no tools: its scripts wait for tools that are still coming through pending namespaces, so an extension that registers tools late from its `tool_call` handler no longer learns which tools a script names. Declare such tools' namespace with `pi.registerPendingNamespace()` instead

  ### Added

  - Added GPT-6.3 Astra (`gpt-6.3-astra`) to the `openai` and `openai-codex` providers. It rejects reasoning effort `none` and `minimal`, so thinking level `off` is unavailable
  - Added `pi.registerPendingNamespace(namespace, ready)` and `pi.getPendingNamespaces()` to declare a tool namespace whose tools are still coming, named `<namespace>__<tool>`; `ready` resolves once they are registered or rejects with why they will not come. The `codemode` section lists it as connecting while none of its tools are there, and a codemode script may call its tools before they are registered, spelled in any case: the call shows as running and waits for them, a minute at most, then fails saying whether the namespace failed, is still connecting, or has no such tool. A lookup (`api()` and the others) that names a pending namespace waits for it the same way; a search across namespaces answers right away and lists the namespaces still connecting

  ### Changed

  - Codemode scripts no longer wait for MCP servers they might reach before they start. A server with `codemode` or `deferred` tools is a pending namespace while it connects without tools registered (its first connection, and a reconnect or sign-in after a failure): the `codemode` section lists it as connecting instead of the `mcp_servers` section, and only the calls and lookups that name it wait for it, so a slow server such as one that launches an application first holds up only the scripts that use it
  - The one-time Pi to Radius intro no longer plays on startup.
  - Made regular-mode rendering of long transcripts faster: rows above the screen whose line did not change reuse the last frame's result. A frame of a 50,000-line transcript takes about 8 ms instead of 57 ms, and the renderer holds about 40 MB less ([#6665](https://github.com/earendil-works/pi/issues/6665), [#12991](https://github.com/earendil-works/pi/pull/12991) by [@petrroll](https://github.com/petrroll))
  - Made wrapping, truncation and overlay compositing of non-ASCII text faster by skipping `Intl.Segmenter` for characters that always stand alone, including Greek and Cyrillic ([#6665](https://github.com/earendil-works/pi/issues/6665), [#12990](https://github.com/earendil-works/pi/pull/12990) by [@petrroll](https://github.com/petrroll))

  ### Fixed

  - Fixed the system prompt's `model` section naming the previous model after a model switch for extensions: `before_agent_start` (`event.systemPrompt`, `systemPromptOptions`, `ctx.getSystemPrompt()`) and `ctx.getSystemPromptOptions()` showed the model of the last reload, and an extension returning a `systemPrompt` built from it sent that model to the new one
  - Fixed llama.cpp thinking levels: models whose chat template reports reasoning effort levels (llama.cpp's `chat_template_caps.reasoning_effort_levels`, such as Qwen3.8 with `low`, `medium`, `xhigh`) now offer exactly those levels and send them as `reasoning_effort` with `enable_thinking: true` in `chat_template_kwargs`, so a level also turns thinking on where the server or preset sets `reasoning = off`, instead of only off and medium with the template's default effort; sleeping models keep their thinking levels, and unloaded models keep the levels a refresh found while they ran ([#10702](https://github.com/earendil-works/pi/issues/10702), [#12992](https://github.com/earendil-works/pi/pull/12992) by [@petrroll](https://github.com/petrroll), [#12994](https://github.com/earendil-works/pi/pull/12994) by [@petrroll](https://github.com/petrroll))
  - Fixed the cache miss notice blaming a model switch after cache warming on providers whose returned model ID differs from the configured one (e.g. GitHub Copilot `claude-opus-5.5` served as `claude-opus-5-5`) ([#13009](https://github.com/earendil-works/pi/issues/13009), [#13024](https://github.com/earendil-works/pi/pull/13024) by [@petrroll](https://github.com/petrroll))
  - Fixed the same `AGENTS.md` being added to the system prompt twice when the agent dir and an ancestor directory reach it through a symlink or, on Windows, in different casing (`PI_CODING_AGENT_DIR=C:\Temp\demo` for `C:\Temp\Demo`). Extension discovery now also loads a symlinked extension file once, and file edits now share one queue for a new file named in different casing on Windows ([#13004](https://github.com/earendil-works/pi/issues/13004), [#12534](https://github.com/earendil-works/pi/issues/12534), [#8116](https://github.com/earendil-works/pi/issues/8116), [#13027](https://github.com/earendil-works/pi/pull/13027) by [@petrroll](https://github.com/petrroll))
  - Fixed Qwen Token Plan models with a thinking toggle (qwen3.8, DeepSeek V4, Kimi K3.1) turning thinking level `off` into `low`, and capped thinking on toggle-only qwen3.6/qwen3.7 models with `thinking_budget` ([#12996](https://github.com/earendil-works/pi/issues/12996), [#13023](https://github.com/earendil-works/pi/pull/13023) by [@petrroll](https://github.com/petrroll))
* Fri Dec 11 2026 github-actions - 1.9.1-1
- update to 1.9.1
  ### New Features

  - Shipped Radius memberships. Radius extends Pi, starting with Inference. Read more [here](https://earendil.com/posts/radius/).

  ### Changed

  - The system prompt now names the model it is sent to in a `model` section, which follows model switches. Without it, Qwen4 35B A3B skipped reasoning on about half of its agent turns.
  - Radius now defaults to `deepseek-v4.1-flash`; the `balanced` virtual model was retired.

  ### Fixed

  - Fixed the exported session header (`/export`, `/share`, `--export`) to count the same token and cost usage as `/session`: tool results, cache warming, compactions and branch summaries, not only assistant replies ([#12762](https://github.com/earendil-works/pi/issues/12762), [#12763](https://github.com/earendil-works/pi/pull/12763) by [@acmerfight](https://github.com/acmerfight))
  - Fixed slow resizes and redraws of long transcripts, where width measurement of framed lines (box drawing, block elements) and other non-ASCII text such as Latin, arrows and CJK fell back to `Intl.Segmenter` on every line ([#12869](https://github.com/earendil-works/pi/issues/12869), [#12883](https://github.com/earendil-works/pi/pull/12883) by [@muyiyr](https://github.com/muyiyr))
  - Fixed `pi update` on Bun global installs resetting a launcher edited to run pi on Bun (`#!/usr/bin/env bun`) back to Node; the update now keeps the Bun shebang
  - Fixed pi hanging on exit, `/reload`, or disabling an MCP server when a stdio server's launcher exited and left a process holding its output open; closing now gives up after about 2.5 seconds ([#12749](https://github.com/earendil-works/pi/issues/12749))
  - Fixed MCP servers started through a wrapper (`cmd /c x.bat`, `npx`) and what they started being left running on Windows when pi exits without closing them, for example after a crash or a repeated SIGTERM during shutdown ([#12749](https://github.com/earendil-works/pi/issues/12749))
* Thu Dec 10 2026 roworu - 1.9.0-1
- initial package from upstream release binary
