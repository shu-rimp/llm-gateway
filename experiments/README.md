# experiments
vLLM과 Ollama에 같은 모델을 올리고, 동시 요청을 보냈을 때 걸리는 시간을 비교했습니다. LiteLLM으로 vLLM이 꺼지면 Ollama로 넘어가는 폴백도 설정해 봤습니다.

- `bench.py`: 동시 요청 N개를 보내 걸린 시간을 측정
- `litellm.yaml`: vLLM → Ollama 폴백 설정

## 사용한 모델
- vLLM: `Qwen/Qwen2.5-1.5B-Instruct`
- Ollama: `qwen2.5:1.5b`
- GPU: RTX 4070 Ti 12GB, 요청당 256토큰 생성

## 결과
| 동시 요청 | vLLM | Ollama (병렬 16) | Ollama (병렬 1) |
|---|---:|---:|---:|
| 1개 | 2.1s | - | 2.9s |
| 16개 | **2.4s** | 5.6s | 15.9s |

- 병렬: Ollama가 동시에 처리하는 요청 수 (`OLLAMA_NUM_PARALLEL`)
