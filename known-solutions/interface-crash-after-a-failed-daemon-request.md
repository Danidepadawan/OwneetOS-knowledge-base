---
type: known-solution
description: "The interface crashes (SEGV) and the session restarts, e.g. right after the first setup's Wi-Fi connection, the first setup asked again; the journal shows \"QIODevice::read (QTcpSocket): device not open\" just before: a finished owneetd request's socket called back into freed memory."
status: solved
seen: 2026-12-06
updated: 2026-12-06
tags: [known-solution, frontend, crash, owneetd]
---
# The interface crashes after a failed request to owneetd

## Symptom

On the NiPoGi (2026-12-06, live): 2 s after "connected to Wi-Fi" in the first setup, the interface vanished and
`owneet-session` restarted gamescope; the language and the network were asked again ([[open-items]] 57). Journal:
`[w] QIODevice::read (QTcpSocket): device not open`, then `owneet-frontend ... terminated abnormally with signal
11/SEGV`, then gamescope `Primary child shut down!` and `gamescope stopped (exit code 0)`. The same warning without a
crash 2 minutes later.

## Cause

`Daemon::request` (`frontend/owneet-frontend/src/backend/owneet/Daemon.cpp`) ended a request that failed
(`errorOccurred`) or timed out by deleting its answer buffer and calling `deleteLater()` on a socket still connected,
its handlers still attached. The socket's destructor closes it and emits `disconnected`; the handler read the closed
socket (the warning: on Linux a `QLocalSocket` is a `QTcpSocket` inside) and wrote into the freed buffer. The crash
depended on what the freed memory held then. The coredump's stack: `QLocalSocket::~QLocalSocket` → `close` →
`QAbstractSocket::disconnectFromHost` → a slot in `owneet-frontend` → SEGV in QtCore.

## Solution

`owneet-frontend` 0.49.3 (commit `a125654`): the socket's handlers are taken off before it is deleted, the timer is
stopped, and the buffer is shared by the handlers (`std::shared_ptr`), so it lives as long as they do. The event
stream's socket is also disconnected from the interface before its `deleteLater()`.

## How we found it

The journal on the stick held the coredump's stack trace (systemd-coredump writes it there); the frames
`QLocalSocket` destructor → `disconnectFromHost` pointed at the requests' sockets, and the warning 2 ms before it at
a read on a closed socket.

## Watch out

Never free what a Qt object's handlers use while the object can still emit: disconnect first, then `deleteLater()`.
