"""Introsort MCP Server.

Intro Sort (Insertion + Quick + Heap hybrid) exposed as MCP tools.
Data Structures Term Project (2026 Spring), Group 9.
"""
import time
import tracemalloc

from mcp.server.fastmcp import FastMCP

from introsort import IntrosortEngine

mcp = FastMCP("Introsort Server")

# Stats of the most recent run (read by the stat tools)
_state = {
    "compare_count": 0,
    "swap_count": 0,
    "runtime_ms": 0.0,
    "memory_bytes": 0,
    "trace": [],
}


def _execute(array, collect_trace=False):
    tracemalloc.start()
    engine = IntrosortEngine(collect_trace)
    start = time.perf_counter()
    result = engine.run(array)
    elapsed_ms = (time.perf_counter() - start) * 1000
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    _state.update({
        "compare_count": engine.cmp_count,
        "swap_count": engine.swp_count,
        "runtime_ms": elapsed_ms,
        "memory_bytes": peak,
        "trace": engine.trace,
    })
    return result


# ---- MCP tools (common ADT) ---------------------------------------------
@mcp.tool()
def sort(array: list[int]) -> dict:
    """Sort the input array with Introsort and return the result with stats."""
    sorted_arr = _execute(array)
    return {
        "sorted": sorted_arr,
        "compare_count": _state["compare_count"],
        "swap_count": _state["swap_count"],
        "runtime_ms": round(_state["runtime_ms"], 4),
        "memory_bytes": _state["memory_bytes"],
    }


@mcp.tool()
def sort_with_trace(array: list[int]) -> dict:
    """Sort and record which algorithm handled each sub-range."""
    sorted_arr = _execute(array, collect_trace=True)
    algo_usage = {}
    for step in _state["trace"]:
        algo = step["algorithm"]
        algo_usage[algo] = algo_usage.get(algo, 0) + 1
    return {
        "sorted": sorted_arr,
        "trace": _state["trace"],
        "algorithm_usage": algo_usage,
    }


@mcp.tool()
def compare_count() -> int:
    """Number of comparisons in the most recent sort."""
    return _state["compare_count"]


@mcp.tool()
def swap_count() -> int:
    """Number of swaps/moves in the most recent sort."""
    return _state["swap_count"]


@mcp.tool()
def runtime() -> dict:
    """Execution time of the most recent sort."""
    return {"runtime_ms": round(_state["runtime_ms"], 4)}


@mcp.tool()
def memory_usage() -> dict:
    """Peak memory usage of the most recent sort."""
    return {
        "memory_bytes": _state["memory_bytes"],
        "memory_kb": round(_state["memory_bytes"] / 1024, 2),
    }


@mcp.tool()
def is_stable() -> dict:
    """Whether Introsort is a stable sort."""
    return {
        "stable": False,
        "reason": "Quick/Heap 단계에서 동일값의 상대 순서가 보존되지 않음 (Insertion Sort 구간만 안정)",
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
