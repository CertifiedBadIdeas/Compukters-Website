For multiple processes, use the [system network service](../players/peripherals.md#share-a-cable-between-applications).
Each enabled instance owns one stack. The online event loop wakes for incoming frames, local
mail, stop and the nearest protocol deadline. It reaps exited owners before dispatch, drains
up to eight IPC requests and advances pending socket operations. With outstanding bindings
the service also checks for abandoned ports at least every 20 link ticks while running.
The socket client waits for mail or peer exit and reuses the remaining timeout on unrelated mail.

[Named messages](../players/peripherals.md#send-a-message-over-a-cable) share the same
socket owner. Up to eight callers can share a pending discovery scan on one interface.
Replies go directly to the requesting neighbor. The daemon drops the directory on disconnect.
`Messages.ping` and `MessageClient.ping` now time ICMPv4 Echo. The name overload
uses local discovery first. `MessageClient.probe` retains the local UDP service check.
On a standalone stack, `stack.ping(destination, ttl)` accepts a hop limit of 1–255.
Incoming echo requests are answered while the stack pumps frames. ICMP errors for
unbound UDP ports can be read from the standalone stack's raw packet queue.
Rebuild the Guest programs and daemon together for the new IPC operation.

On the native fleet, `Network.readOrMessage(nic, ticks)` reads at most one envelope. It returns
an empty array on timeout, stop or local mail. `Network.awaitMessage(ticks, peerPid)` watches
the process mailbox, optionally waking if a peer exits. Use PID zero to watch only mail and
stop. The result is the remaining computer ticks, -1 on timeout or -2 on stop or peer exit.
Both calls report checkpoint interruption as `IOException` with the original cause. After
restore, the online daemon reacquires the interface. Clients must reopen invalidated sockets.
Neither call consumes mail. Read it with `Ipc.receive(false)` and keep one reader per process.

An unresolved send probes the next hop twice over 40 link ticks while other clients progress.
A link generation change or an expired lease drops all bindings and restarts address acquisition.
Address acquisition can delay IPC. The service acquires a fresh lease on expiry.
