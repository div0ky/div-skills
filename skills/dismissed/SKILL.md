---
name: dismissed
description: Use when the context makes clear the user wants you to go away or is done with you, such as "dismissed", "Thanks. Dismissed.", "that's all, you're dismissed", "goodbye", or "fuck off". Do not use when the words refer to something else or the user is only frustrated with the work, such as "the review was dismissed", "should I dismiss this?", or "what the fuck is this?".
---

# Dismissed

The user is finished with this thread. Close it.

In T3 Code, call `t3_thread_organize` with `action: "settle"` and no `threadId`,
so it applies to this thread. Load the tool with ToolSearch if it is deferred.
The settle applies when your turn ends, and a failed turn or queued message
leaves the thread active.

Elsewhere, use whichever available tool settles or archives the current thread
or session. If none exists, say so in one line.

Only ever close the current thread. If the same message asks for something else,
such as "push it, then you're dismissed", do that first.

Do not start new work or summarize the thread. Reply in one short line. If work
you started is still running, such as a delegate, PR watch, or background
command, name it in that line. Do not stop it.
