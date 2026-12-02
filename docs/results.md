# 실험 결과와 분석

## 테스트 케이스 (팀 공통, n = 20)

| # | Input | Array |
|---|---|---|
| 1 | Random | `[45, 12, 89, 5, 67, 23, 91, 34, 72, 18, 56, 3, 80, 29, 61, 41, 14, 77, 50, 22]` |
| 2 | Nearly Sorted | `[1, 2, 4, 3, 5, 6, 8, 7, 9, 10, 12, 11, 13, 14, 16, 15, 17, 18, 20, 19]` |
| 3 | Reverse Sorted | `[20, 19, 18, …, 1]` |
| 4 | Many Duplicates | `[5, 5, 1, 9, 5, 1, 9, 5, 5, 9, 1, 5, 9, 1, 5, 5, 1, 9, 5, 1]` |

## Heap Sort vs Intro Sort

| Input | Compare (Heap) | Compare (Intro) | Swap (Heap) | Swap (Intro) | Memory (Heap) |
|---|---|---|---|---|---|
| Random | 113 | 95 | 71 | 69 | 1.2 KB |
| Nearly Sorted | 121 | 43 | 81 | 7 | 0.6 KB |
| Reverse Sorted | 105 | 91 | 62 | 72 | 0.6 KB |
| Many Duplicates | 100 | 58 | 50 | 34 | 0.6 KB |

n = 20이면 첫 분할 한 번 뒤에 양쪽 구간이 16 이하가 되어 삽입 정렬로 처리됩니다 (`algorithm_usage`: quick_sort 1, insertion_sort 2).
그래서 거의 정렬된 입력에서 삽입 정렬의 장점이 그대로 드러납니다.

## 피벗 전략에 따른 차이

같은 Intro Sort라도 피벗 선택 방식에 따라 역순 배열의 비교 횟수가 크게 달랐습니다.

| 구현 | 피벗 | Reverse Sorted 비교 횟수 |
|---|---|---|
| 팀원 구현 | 맨 오른쪽 원소 | 177 |
| 이 저장소 | Median-of-Three | 91 |

맨 오른쪽 원소를 피벗으로 쓰면 역순 배열에서 분할이 한쪽으로 완전히 쏠립니다.
Median-of-Three는 양 끝과 가운데 값의 중앙값을 피벗으로 써서 분할을 균형 있게 만듭니다.

## 알고리즘 비교

| Algorithm | Worst Case | Memory | Best Test Case | Key Weakness |
|---|---|---|---|---|
| Insertion Sort | O(n²) | O(1) | Nearly sorted | Reverse sorted data |
| Quick Sort | O(n²) | O(log n) | Random | Pivot-sensitive |
| Heap Sort | O(n log n) | O(1) | Consistent | Higher swap count |
| Intro Sort | O(n log n) | O(log n) | Balanced across inputs | Complex implementation |

**결론**: 모든 상황에서 가장 좋은 전통적 정렬은 없습니다. Intro Sort는 입력 상황에 따라 세 알고리즘을 바꿔 쓰면서 각각의 약점을 피합니다.
