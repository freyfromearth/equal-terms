# Why two requests switched places after a restart

An Equal Terms worker recovered every pending request from a checkpoint and still picked the wrong one next. Two follow-ups were due at the same time. The scheduler used their original queue order to break the tie.

## The test that caught it

A worker exited after recording one send, leaving the two tied requests pending. The test compared a restarted run with an uninterrupted run for each possible order of the two follow-ups.

One comparison passed. In the other, the restarted worker dispatched the requests in reverse order. A separate validation check caught the mismatch and blocked the result from being published.

## The queue was hiding in the keys

The checkpoint writer used request identifiers as JSON object keys and sorted them to produce consistent output. When the worker reloaded the queue, it inherited the sorted order. The passing case happened to start in that order.

The fix stored the queue as a list of pairs. That made order explicit while keeping key sorting enabled elsewhere. After the fix, both restarted runs matched their uninterrupted counterparts. The earlier request went out once in each run. These checks cover one interruption point.

## Try both orders

The [Python example](replay.py) isolates the serialization step with two fictional requests due at the same time. It omits the worker process and database. Here’s what happens with `json.dumps(sort_keys=True)` in both formats.

| Arrival order | Restored from an object | Restored from a list |
| --- | --- | --- |
| Zebra → Amber | Amber → Zebra | Zebra → Amber |
| Amber → Zebra | Amber → Zebra | Amber → Zebra |

Python considers the original and restored dictionaries equal in both rows. Testing only the second row would also make both formats look correct.

**Test the next action.** The [regression tests](test_replay.py) check which request runs first, all six arrival orders of a three-way tie and a case where an earlier due time takes priority.

[Back to Equal Terms](README.md) · [Research design](research.md)
