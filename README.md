# Pitch Type Classification

투구의 무브먼트·구속·로케이션을 다양한 방식으로 탐색한 세 개의 독립 실험입니다. 현재 어느 하나를 대표 분석으로 지정하지 않습니다.

## 구조

```text
data/raw/         저장된 Statcast 입력
experiments/      동등한 세 개의 독립 실험
outputs/figures/  기존 및 생성 그림
archive/          기존 의존성 기록
```

## 독립 실험

- `experiments/main.py`: 특정 투수에 대해 KMeans, DBSCAN, HDBSCAN 군집을 실제 구종과 비교합니다. 네트워크가 필요하며 선수 ID와 기간이 코드에 고정되어 있습니다.
- `experiments/3dscatter.py`: 선수와 기간을 대화형으로 입력해 구종별 3D 산점도를 표시합니다.
- `experiments/line.py`: 저장된 Pepiot·Uceta 데이터로 포심 로케이션을 비교해 `outputs/figures/pepiot_uceta_location.png`를 생성합니다.

`fig.png`와 `epsilon_lnn.png`는 생성 코드와의 연결을 확정할 근거가 없어 이름을 바꾸지 않고 보존합니다.

## Windows 가상환경

이 폴더 전용 Python 3.12 `.venv`와 의존성을 구성했습니다. PowerShell에서 사용합니다.

```powershell
Set-Location '<BASEBALL_ROOT>\01_Research\06_Pitchtype_Classification'
. .\.venv\Scripts\Activate.ps1
python -m pip check
```

활성화 없이 `.\.venv\Scripts\python.exe`로 실행할 수도 있습니다.
VS Code에서는 이 프로젝트 폴더를 열고 `.venv` 인터프리터/노트북 커널을 선택합니다.
`requirements-windows.txt`는 Windows 의존성, `requirements-windows.lock.txt`는 실제 설치 버전입니다.
환경 재생성은 이 프로젝트 폴더에서 실행합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-windows.txt
```

새 환경의 로컬 모듈 경로 등록은 [공통 환경 설정](../../README.md#프로젝트별-환경-설정)을 따릅니다.
