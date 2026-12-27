# make — Makefile targets variables phony pattern rules

- Category: IDE_Languages_Build_Protocols
- Library ID: /websites/gnu_software_make_manual
- Source: Context7 MCP

### Pattern rule with % in target and prerequisite

Source: https://www.gnu.org/software/make/manual/html_node/Pattern-Intro.html

Shows the general form of a pattern rule: the '%' in the target matches a nonempty stem, and the same stem is substituted into prerequisites. The rule applies when the target pattern matches a file name and all prerequisites (after substitution) exist or can be made.

```makefile
%.o : %.c ; recipe…
```

--------------------------------

### Using Implicit Rules > Defining and Redefining Pattern Rules

Source: https://www.gnu.org/software/make/manual/html_node/Pattern-Rules.html

You define an implicit rule by writing a _pattern rule_. A pattern rule looks like an ordinary rule, except that its target contains the character ‘%’ (exactly one of them). The target is considered a pattern for matching file names; the ‘%’ can match any nonempty substring, while other characters match only themselves. The prerequisites likewise use ‘%’ to show how their names relate to the target name.

Thus, a pattern rule ‘%.o : %.c’ says how to make any file stem.o from another file stem.c.

Note that expansion using ‘%’ in pattern rules occurs **after** any variable or function expansions, which take place when the makefile is read. See How to Use Variables, and Functions for Transforming Text.

--------------------------------

### Declaring clean as .PHONY

Source: https://www.gnu.org/software/make/manual/html_node/Phony-Targets.html

Declares the clean target as phony by making it a prerequisite of the special target .PHONY. This ensures 'make clean' runs the recipe regardless of whether a file named clean exists.

```makefile
.PHONY: clean
clean:
        rm *.o temp
```

--------------------------------

### 4.6 Phony Targets

Source: https://www.gnu.org/software/make/manual/html_node/Phony-Targets.html

The implicit rule search (see Using Implicit Rules) is skipped for `.PHONY` targets. This is why declaring a target as `.PHONY` is good for performance, even if you are not worried about the actual file existing.

A phony target should not be a prerequisite of a real target file; if it is, its recipe will be run every time `make` considers that file. As long as a phony target is never a prerequisite of a real target, the phony target recipe will be executed only when the phony target is a specified goal (see Arguments to Specify the Goals).

You should not declare an included makefile as phony. Phony targets are not intended to represent real files, and because the target is always considered out of date make will always rebuild it then re-execute itself (see How Makefiles Are Remade). To avoid this, `make` will not re-execute itself if an included file marked as phony is re-built.

--------------------------------

### 4.6 Phony Targets

Source: https://www.gnu.org/software/make/manual/html_node/Phony-Targets.html

Phony targets are also useful in conjunction with recursive invocations of `make` (see Recursive Use of `make`). In this situation the makefile will often contain a variable which lists a number of sub-directories to be built. A simplistic way to handle this is to define one rule with a recipe that loops over the sub-directories, like this:

```
SUBDIRS = foo bar baz

subdirs:
        for dir in $(SUBDIRS); do \
          $(MAKE) -C $$dir; \
        done
```

There are problems with this method, however. First, any error detected in a sub-make is ignored by this rule, so it will continue to build the rest of the directories even when one fails. This can be overcome by adding shell commands to note the error and exit, but then it will do so even if `make` is invoked with the `-k` option, which is unfortunate. Second, and perhaps more importantly, you cannot take full advantage of `make`’s ability to build targets in parallel (see Parallel Execution), since there is only one rule. Each individual makefile’s targets will be built in parallel, but only one sub-directory will be built at a time.

By declaring the sub-directories as `.PHONY` targets (you must do this as the sub-directory obviously always exists; otherwise it won’t be built) you can remove these problems:

```
SUBDIRS = foo bar baz

.PHONY: subdirs $(SUBDIRS)

subdirs: $(SUBDIRS)

$(SUBDIRS):
        $(MAKE) -C $@

foo: baz
```

Here we’ve also declared that the foo sub-directory cannot be built until after the baz sub-directory is complete; this kind of relationship declaration is particularly important when attempting parallel builds.
