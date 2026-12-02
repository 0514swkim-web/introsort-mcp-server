# Introsort MCP Server

Insertion · Quick · Heap Sort를 섞은 하이브리드 정렬인 **Intro Sort**를 **MCP 서버**로 구현한 프로젝트입니다.
LLM이 MCP 도구로 정렬을 실행하고, 비교·교환 횟수, 실행 시간, 메모리 사용량을 받아 다른 정렬 알고리즘과 비교합니다.

> 자료구조 및 실습 텀프로젝트 (2026년 1학기) · 5인 팀 (Group 9) · 이 저장소는 팀 프로젝트 중 **제가 맡은 Intro Sort 서버** 부분입니다.

## How it works

```
max_depth = 2 × ⌊log₂ n⌋

size ≤ 16      → Insertion Sort   (작은 구간에서 빠름)
depth == 0     → Heap Sort        (재귀가 깊어지면 전환해 최악 O(n log n) 보장)
otherwise      → Quick Sort       (Median-of-Three 피벗으로 분할 후 재귀)
```

| | Average | Worst | Space | Stable |
|---|---|---|---|---|
| Intro Sort | O(n log n) | O(n log n) | O(log n) | No |

## MCP Tools (팀 공통 ADT)

| Tool | 설명 |
|---|---|
| `sort(array)` | 정렬 결과와 통계를 반환 |
| `sort_with_trace(array)` | 구간별로 쓰인 알고리즘 기록과 `algorithm_usage` 집계를 반환 |
| `compare_count()` | 직전 정렬의 비교 횟수 |
| `swap_count()` | 직전 정렬의 교환·이동 횟수 |
| `runtime()` | 직전 정렬의 실행 시간 (ms) |
| `memory_usage()` | 직전 정렬의 최대 메모리 사용량 (tracemalloc) |
| `is_stable()` | 안정 정렬 여부와 그 이유 |

## Project structure

```
introsort.py          # 정렬 엔진 (비교/교환 카운트, trace)
introsort_server.py   # FastMCP 서버 + MCP 도구 정의
tests/                # 단위 테스트 (발표 수치 재현 포함)
docs/results.md       # 실험 결과와 분석
```

## Run

```bash
pip install -r requirements.txt
python introsort_server.py          # stdio로 MCP 서버 실행
python -m unittest discover tests   # 테스트 (mcp 패키지 없이도 실행 가능)
```

Claude Desktop 등 MCP 클라이언트 설정 예시:

```json
{
  "mcpServers": {
    "introsort": {
      "command": "python",
      "args": ["/absolute/path/to/introsort_server.py"]
    }
  }
}
```

## Results (n = 20)

| Input | Compare (Heap) | Compare (Intro) | Swap (Heap) | Swap (Intro) |
|---|---|---|---|---|
| Random | 113 | **95** | 71 | **69** |
| Nearly Sorted | 121 | **43** | 81 | **7** |
| Reverse Sorted | 105 | **91** | 62 | 72 |
| Many Duplicates | 100 | **58** | 50 | **34** |

- 거의 정렬된 배열에서 Heap Sort보다 비교 횟수가 약 65% 적었습니다.
- 메모리는 O(1)인 Heap Sort가 더 효율적이었습니다.

자세한 분석은 [docs/results.md](docs/results.md)에 있습니다.

## Notes

- 원본 소스 파일이 남아 있지 않아, 발표 자료에 실린 코드를 바탕으로 복원했습니다. 발표 때 보고한 비교·교환 횟수가 그대로 재현되는 것을 테스트로 확인합니다.
- `sort_with_trace`에서 Quick Sort 분할 단계(`quick_sort`)도 trace에 남도록 했습니다.
