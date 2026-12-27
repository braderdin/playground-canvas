# ripgrep — rg flags glob type multiline replace hidden ignore

- Category: Shell_PowerShell_Dev_Tools
- Library ID: /burntsushi/ripgrep
- Source: Context7 MCP

### -g/--glob flag definition (glob includes/excludes)

Source: https://github.com/burntsushi/ripgrep/blob/master/crates/core/flags/defs.rs

Documents the glob flag: how to include/exclude files (prefix a glob with ! to exclude, or use -G/--glob-not), that later globs take precedence, and crucially that globs always override any other ignore logic — meaning glob excludes still apply even when --no-ignore is used. update() just collects the glob strings.

```rust
/// -g/--glob
#[derive(Debug)]
struct Glob;

impl Flag for Glob {
    fn is_switch(&self) -> bool {
        false
    }
    fn name_short(&self) -> Option<u8> {
        Some(b'g')
    }
    fn name_long(&self) -> &'static str {
        "glob"
    }
    fn doc_variable(&self) -> Option<&'static str> {
        Some("GLOB")
    }
    fn doc_category(&self) -> Category {
        Category::Filter
    }
    fn doc_short(&self) -> &'static str {
        r"Include or exclude file paths."
    }
    fn doc_long(&self) -> &'static str {
        r#"
Include or exclude files and directories for searching that match the given
glob. This always overrides any other ignore logic. Multiple glob flags may
be used. Globbing rules match \fB.gitignore\fP globs. Precede a glob with a
\fB!\fP to exclude it, alternatively use the \flag{glob-not} flag for negation.
If multiple globs match a file or directory, the glob
given later in the command line takes precedence.
.sp
As an extension, globs support specifying alternatives:
.BI "\-g " 'ab{c,d}'
is equivalent to
.BI "\-g " "abc " "\-g " abd.
Empty alternatives like
.BI "\-g '" ab{,c} '
are not currently supported. Note that this syntax extension is also currently
enabled in \fBgitignore\fP files, even though this syntax isn't supported by
git itself. ripgrep may disable this syntax extension in gitignore files, but
it will always remain available via the \flag{glob} flag.
.sp
When this flag is set, every file and directory is applied to it to test for
a match. For example, if you only want to search in a particular directory
\fIfoo\fP, then
.BI "\-g " foo
is incorrect because \fIfoo/bar\fP does not match
the glob \fIfoo\fP. Instead, you should use
.BI "\-g '" foo/** '.
.sp
A \flag{glob} value with prefix \fB!\fP is equivalent to \flag{glob-not}.
.sp
Note that this flag has no effect if a subsequent \flag{glob} or
\flag{glob-not} flag re-includes a file or directory that this flag excludes.
"#
    }

    fn update(&self, v: FlagValue, args: &mut LowArgs) -> anyhow::Result<()> {
        let glob = convert::string(v.unwrap_value())?;
        args.globs.push(glob);
        Ok(())
    }
}

```

--------------------------------

### --multiline lifts the line-oriented match restriction

Source: https://github.com/burntsushi/ripgrep/blob/master/crates/core/flags/defs.rs

The --multiline flag definition explains that by default ripgrep is line-oriented: a match cannot include a line terminator, \n in a pattern is explicitly forbidden, and \p{any} excludes \n. Enabling --multiline lifts this restriction so matches can span lines, with normal searches described as "line-oriented searches".

```rust
    fn doc_long(&self) -> &'static str {
        r#"
This flag enables searching across multiple lines.
.sp
When multiline mode is enabled, ripgrep will lift the restriction that a
match cannot include a line terminator. For example, when multiline mode
is not enabled (the default), then the regex \fB\\p{any}\fP will match any
Unicode codepoint other than \fB\\n\fP. Similarly, the regex \fB\\n\fP is
explicitly forbidden, and if you try to use it, ripgrep will return an error.
However, when multiline mode is enabled, \fB\\p{any}\fP will match any Unicode
codepoint, including \fB\\n\fP, and regexes like \fB\\n\fP are permitted.
.sp
An important caveat is that multiline mode does not change the match semantics
of \fB.\fP. Namely, in most regex matchers, a \fB.\fP will by default match any
character other than \fB\\n\fP, and this is true in ripgrep as well. In order
to make \fB.\fP match \fB\\n\fP, you must enable the "dot all" flag inside the
regex. For example, both \fB(?s).\fP and \fB(?s:.)\fP have the same semantics,
where \fB.\fP will match any character, including \fB\\n\fP. Alternatively, the
\flag{multiline-dotall} flag may be passed to make the "dot all" behavior the
default. This flag only applies when multiline search is enabled.
.sp
There is no limit on the number of the lines that a single match can span.
.sp
\fBWARNING\fP: Because of how the underlying regex engine works, multiline
searches may be slower than normal line-oriented searches, and they may also
use more memory. In particular, when multiline mode is enabled, ripgrep
requires that each file it searches is laid out contiguously in memory (either
by reading it onto the heap or by memory-mapping it). Things that cannot be
memory-mapped (such as \fBstdin\fP) will be consumed until EOF before searching
can begin. In general, ripgrep will only do these things when necessary.
Specifically, if the \flag{multiline} flag is provided but the regex does
not contain patterns that would match \fB\\n\fP characters, then ripgrep
will automatically avoid reading each file into memory before searching it.
Nevertheless, if you only care about matches spanning at most one line, then it
is always better to disable multiline mode.
.sp
This overrides the \flag{stop-on-nonmatch} flag.
"#
    }
```

--------------------------------

### Short form -r for --replace

Source: https://github.com/burntsushi/ripgrep/blob/master/GUIDE.md

Shows the short flag -r as an alias for --replace. Note that -r is not recursive search; ripgrep searches directories recursively by default.

```bash
$ rg fast README.md -r FAST
[snip]

```

--------------------------------

### Replace 'fast' with 'FAST' using --replace

Source: https://github.com/burntsushi/ripgrep/blob/master/GUIDE.md

Uses the --replace flag to replace matched text 'fast' with 'FAST' in output. Only the matching portion is replaced, not the entire line.

```bash
$ rg fast README.md --replace FAST
119:  because it contains most of their features and is generally FASTer. (See
134:  color and full Unicode support. Unlike GNU grep, ripgrep stays FAST while
183:### Is it really FASTer than everything else?
188:Summarizing, ripgrep is FAST because:
193:  optimizations to make searching very FAST. (PCRE2 support can be opted into

```

--------------------------------

### --no-ignore flag definition

Source: https://github.com/burntsushi/ripgrep/blob/master/crates/core/flags/defs.rs

Documents --no-ignore: it disables ignore files (.gitignore, .ignore, .rgignore) and implies no-ignore-dot, no-ignore-exclude, no-ignore-global, no-ignore-parent and no-ignore-vcs, but not --no-ignore-files. The update() shows exactly which flags it sets. Globs are not part of this (they are governed by the separate --glob flag).

```rust
/// --no-ignore
#[derive(Debug)]
struct NoIgnore;

impl Flag for NoIgnore {
    fn is_switch(&self) -> bool {
        true
    }
    fn name_long(&self) -> &'static str {
        "no-ignore"
    }
    fn name_negated(&self) -> Option<&'static str> {
        Some("ignore")
    }
    fn doc_category(&self) -> Category {
        Category::Filter
    }
    fn doc_short(&self) -> &'static str {
        r"Don't use ignore files."
    }
    fn doc_long(&self) -> &'static str {
        r"
When set, ignore files such as \fB.gitignore\fP, \fB.ignore\fP and
\fB.rgignore\fP will not be respected. This implies \flag{no-ignore-dot},
\flag{no-ignore-exclude}, \flag{no-ignore-global}, \flag{no-ignore-parent} and
\flag{no-ignore-vcs}.
.sp
This does not imply \flag{no-ignore-files}, since \flag{ignore-file} is
specified explicitly as a command line argument.
.sp
When given only once, the \flag{unrestricted} flag is identical in
behavior to this flag and can be considered an alias. However, subsequent
\flag{unrestricted} flags have additional effects.
"
    }

    fn update(&self, v: FlagValue, args: &mut LowArgs) -> anyhow::Result<()> {
        let yes = v.unwrap_switch();
        args.no_ignore_dot = yes;
        args.no_ignore_exclude = yes;
        args.no_ignore_global = yes;
        args.no_ignore_parent = yes;
        args.no_ignore_vcs = yes;
        Ok(())
    }
}

```
