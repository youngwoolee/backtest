# 📊 백테스팅 프로그램

2000년 10월부터 현재까지의 삼성전자, SK하이닉스, KOSPI200 수익률을 비교하고 분석하는 백테스팅 프로그램입니다.

## 🚀 주요 기능

### 1. 기본 백테스팅 (`backtest_main.py`)
- **샘플 데이터 기반 분석**: 실제 데이터가 없어도 시뮬레이션된 데이터로 백테스팅 수행
- **수익률 비교**: 삼성전자, SK하이닉스, KOSPI200의 누적 수익률 비교
- **정적 그래프**: 수익률 변화를 한눈에 볼 수 있는 비교 그래프
- **움직이는 그래프**: 영상 제작에 활용 가능한 애니메이션 그래프 (GIF 저장)
- **요약 리포트**: 주요 지표들의 종합 분석 결과

### 2. 고급 백테스팅 (`advanced_backtest.py`)
- **실제 금융 데이터**: FinanceDataReader를 통한 실제 주가 데이터 로드
- **고급 지표**: 변동성, 샤프 비율, 최대 낙폭 등 전문적 분석 지표
- **종합 분석**: 6개 차트로 구성된 종합 분석 대시보드
- **인터랙티브 그래프**: Plotly 기반의 웹 대시보드 (HTML 저장)
- **투자 인사이트**: 데이터 기반의 투자 권장사항

## 📦 설치 방법

### 1. 필요한 패키지 설치
```bash
pip install -r requirements.txt
```

### 2. 또는 개별 설치
```bash
pip install pandas numpy matplotlib plotly yfinance finance-datareader seaborn kaleido
```

## 🎯 사용 방법

### 기본 백테스팅 실행
```bash
python backtest_main.py
```

### 고급 백테스팅 실행
```bash
python advanced_backtest.py
```

## 📈 출력 결과

### 1. 콘솔 출력
- 백테스팅 진행 상황
- 종합 분석 리포트
- 주요 지표 요약

### 2. 그래프 파일
- `static_comparison.png`: 정적 비교 그래프
- `comprehensive_analysis.png`: 종합 분석 그래프
- `animated_returns.gif`: 움직이는 수익률 그래프
- `interactive_backtest_dashboard.html`: 인터랙티브 웹 대시보드

## 🔍 분석 지표

### 기본 지표
- **누적 수익률**: 기준일(2000년 10월) 대비 수익률 변화
- **연평균 수익률**: 전체 기간을 연 단위로 환산한 평균 수익률
- **최고/최저 수익률**: 기간 중 달성한 최고/최저 수익률

### 고급 지표
- **변동성**: 20일 이동 표준편차 기반 연간 변동성
- **샤프 비율**: 위험 대비 수익률 지표
- **최대 낙폭**: 투자 기간 중 경험한 최대 손실 폭
- **월별 수익률**: 월 단위 수익률 분포 및 히트맵

## 🎬 영상 제작 활용

### 움직이는 그래프 (GIF)
- `animated_returns.gif` 파일을 영상 편집 소프트웨어에서 활용
- 10 FPS로 설정되어 부드러운 애니메이션 제공
- 시간에 따른 수익률 변화를 시각적으로 표현

### 인터랙티브 대시보드
- `interactive_backtest_dashboard.html` 파일을 웹 브라우저에서 열어 사용
- 줌인/줌아웃, 호버 정보, 범위 선택 등 인터랙티브 기능 제공

## 📊 데이터 소스

### 실제 데이터 (고급 버전)
- **삼성전자**: 005930 (한국 종목 코드)
- **SK하이닉스**: 000660 (한국 종목 코드)
- **KOSPI200**: KS200 (한국 지수)

### 샘플 데이터 (기본 버전)
- 2000년 10월부터 2024년까지의 시뮬레이션된 주가 데이터
- 실제 시장 상황을 반영한 현실적인 가격 변동 패턴

## 🛠️ 커스터마이징

### 새로운 종목 추가
```python
# advanced_backtest.py의 symbols 딕셔너리에 추가
symbols = {
    'Samsung': '005930',
    'SK_Hynix': '000660',
    'KOSPI200': 'KS200',
    'New_Stock': '종목코드'  # 새로 추가
}
```

### 분석 기간 변경
```python
# main() 함수에서 start_date 변경
analyzer.load_real_data("2010-01-01")  # 2010년 1월부터
```

### 그래프 스타일 변경
```python
# matplotlib 설정 변경
plt.rcParams['figure.figsize'] = (20, 12)
plt.rcParams['font.size'] = 14
```

## ⚠️ 주의사항

1. **데이터 정확성**: 실제 금융 데이터 사용 시 인터넷 연결 필요
2. **메모리 사용량**: 긴 기간 데이터 분석 시 충분한 메모리 확보
3. **라이브러리 호환성**: Python 3.7 이상 권장
4. **한글 폰트**: matplotlib에서 한글 표시를 위한 폰트 설정 필요

## 🆘 문제 해결

### FinanceDataReader 설치 오류
```bash
pip install --upgrade finance-datareader
```

### matplotlib 한글 폰트 문제
```python
# 코드 상단에 추가
import matplotlib.font_manager as fm
plt.rcParams['font.family'] = 'Malgun Gothic'  # Windows
# 또는
plt.rcParams['font.family'] = 'AppleGothic'    # macOS
```

### 메모리 부족 오류
- 분석 기간을 줄이거나
- 데이터 샘플링 간격을 늘리거나
- 가상 메모리 증가

## 📞 문의 및 지원

프로그램 사용 중 문제가 발생하거나 개선 사항이 있으시면 언제든지 문의해 주세요.

---

**Happy Backtesting! 📈💰**


