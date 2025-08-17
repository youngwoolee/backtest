#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
고급 백테스팅 프로그램 - 실제 금융 데이터 사용
삼성전자, SK하이닉스, KOSPI200의 실제 주가 데이터로 백테스팅 수행
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# 한글 폰트 설정
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

class AdvancedBacktestAnalyzer:
    def __init__(self):
        """고급 백테스팅 분석기 초기화"""
        self.portfolio_data = None
        self.normalized_data = None
        self.cumulative_returns = None
        self.volatility_data = None
        
    def load_real_data(self, start_date="2000-10-01", end_date=None):
        """실제 금융 데이터 로드"""
        if end_date is None:
            end_date = datetime.now().strftime("%Y-%m-%d")
            
        print(f"실제 금융 데이터를 로드합니다... ({start_date} ~ {end_date})")
        
        try:
            # FinanceDataReader를 사용한 실제 데이터 로드
            import FinanceDataReader as fdr
            
            # 종목 코드
            symbols = {
                'Samsung': '005930',      # 삼성전자
                'SK_Hynix': '000660',    # SK하이닉스
                'KOSPI200': 'KS200'      # KOSPI 200 지수
            }
            
            data_dict = {}
            
            for name, code in symbols.items():
                print(f"  {name} ({code}) 데이터 로딩 중...")
                try:
                    df = fdr.DataReader(code, start_date, end_date)
                    if not df.empty:
                        data_dict[name] = df['Close']  # 종가만 사용
                        print(f"    ✓ {len(df)} 거래일 데이터 로드 완료")
                    else:
                        print(f"    ✗ 데이터가 비어있습니다")
                except Exception as e:
                    print(f"    ✗ {name} 데이터 로드 실패: {str(e)}")
                    # 샘플 데이터로 대체
                    data_dict[name] = self._generate_sample_data(start_date, end_date, name)
            
            # 모든 데이터를 하나의 데이터프레임으로 통합
            self.portfolio_data = pd.DataFrame(data_dict)
            
            # NaN 값 제거
            self.portfolio_data = self.portfolio_data.dropna()
            
            print(f"데이터 로드 완료: {len(self.portfolio_data)} 거래일")
            return self.portfolio_data
            
        except ImportError:
            print("FinanceDataReader가 설치되지 않았습니다. 샘플 데이터를 사용합니다.")
            return self._generate_all_sample_data(start_date, end_date)
    
    def _generate_sample_data(self, start_date, end_date, asset_name):
        """개별 자산용 샘플 데이터 생성"""
        dates = pd.date_range(start=start_date, end=end_date, freq='D')
        dates = dates[dates.weekday < 5]  # 주말 제거
        
        np.random.seed(hash(asset_name) % 1000)  # 자산별로 다른 시드
        
        if asset_name == 'Samsung':
            base_price = 10000
            daily_return = 0.0005
            volatility = 0.02
        elif asset_name == 'SK_Hynix':
            base_price = 8000
            daily_return = 0.0006
            volatility = 0.025
        else:  # KOSPI200
            base_price = 1000
            daily_return = 0.0004
            volatility = 0.015
        
        prices = [base_price]
        for i in range(1, len(dates)):
            ret = np.random.normal(daily_return, volatility)
            new_price = prices[-1] * (1 + ret)
            prices.append(max(new_price, base_price * 0.1))
        
        return pd.Series(prices, index=dates)
    
    def _generate_all_sample_data(self, start_date, end_date):
        """모든 자산용 샘플 데이터 생성"""
        print("샘플 데이터를 생성합니다...")
        
        dates = pd.date_range(start=start_date, end=end_date, freq='D')
        dates = dates[dates.weekday < 5]
        
        # 삼성전자
        samsung_prices = self._generate_sample_data(start_date, end_date, 'Samsung')
        hynix_prices = self._generate_sample_data(start_date, end_date, 'SK_Hynix')
        kospi_prices = self._generate_sample_data(start_date, end_date, 'KOSPI200')
        
        self.portfolio_data = pd.DataFrame({
            'Samsung': samsung_prices,
            'SK_Hynix': hynix_prices,
            'KOSPI200': kospi_prices
        })
        
        return self.portfolio_data
    
    def calculate_advanced_metrics(self):
        """고급 지표 계산"""
        if self.portfolio_data is None:
            raise ValueError("먼저 데이터를 로드해주세요.")
        
        print("고급 지표를 계산합니다...")
        
        # 기본 수익률 계산
        self.calculate_returns()
        
        # 변동성 계산 (20일 이동 표준편차)
        self.volatility_data = self.portfolio_data.pct_change().rolling(window=20).std() * np.sqrt(252) * 100
        
        # 샤프 비율 계산
        daily_returns = self.portfolio_data.pct_change().dropna()
        risk_free_rate = 0.02  # 연 2% 가정
        excess_returns = daily_returns - risk_free_rate/252
        
        sharpe_ratios = {}
        for column in daily_returns.columns:
            if len(daily_returns[column].dropna()) > 0:
                sharpe = (excess_returns[column].mean() * 252) / (daily_returns[column].std() * np.sqrt(252))
                sharpe_ratios[column] = sharpe
        
        # 최대 낙폭 (Maximum Drawdown) 계산
        max_drawdowns = {}
        for column in self.portfolio_data.columns:
            cumulative = (1 + self.portfolio_data[column].pct_change()).cumprod()
            running_max = cumulative.expanding().max()
            drawdown = (cumulative - running_max) / running_max * 100
            max_drawdowns[column] = drawdown.min()
        
        print("고급 지표 계산 완료!")
        
        return {
            'volatility': self.volatility_data,
            'sharpe_ratios': sharpe_ratios,
            'max_drawdowns': max_drawdowns
        }
    
    def calculate_returns(self):
        """수익률 계산"""
        if self.portfolio_data is None:
            raise ValueError("먼저 데이터를 로드해주세요.")
        
        print("수익률을 계산합니다...")
        
        # 기준일 주가로 정규화
        self.normalized_data = self.portfolio_data / self.portfolio_data.iloc[0]
        
        # 누적 수익률 계산
        self.cumulative_returns = (self.normalized_data - 1) * 100
        
        print("수익률 계산 완료!")
        return self.cumulative_returns
    
    def plot_comprehensive_analysis(self, save_path=None):
        """종합 분석 그래프 생성"""
        if self.cumulative_returns is None:
            self.calculate_returns()
        
        # 고급 지표 계산
        metrics = self.calculate_advanced_metrics()
        
        fig, axes = plt.subplots(3, 2, figsize=(20, 15))
        fig.suptitle('종합 백테스팅 분석 결과', fontsize=20, fontweight='bold')
        
        # 1. 누적 수익률 비교
        ax1 = axes[0, 0]
        for column in self.cumulative_returns.columns:
            ax1.plot(self.cumulative_returns.index, self.cumulative_returns[column], 
                    label=column, linewidth=2)
        
        ax1.set_title('누적 수익률 비교', fontsize=14, fontweight='bold')
        ax1.set_ylabel('누적 수익률 (%)', fontsize=12)
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)
        ax1.axhline(y=0, color='black', linestyle='--', alpha=0.5)
        
        # 2. 가격 변화
        ax2 = axes[0, 1]
        for column in self.normalized_data.columns:
            ax2.plot(self.normalized_data.index, self.normalized_data[column], 
                    label=column, linewidth=2)
        
        ax2.set_title('정규화된 가격 변화', fontsize=14, fontweight='bold')
        ax2.set_ylabel('정규화된 가격', fontsize=12)
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3)
        
        # 3. 변동성
        ax3 = axes[1, 0]
        for column in self.volatility_data.columns:
            ax3.plot(self.volatility_data.index, self.volatility_data[column], 
                    label=column, linewidth=1, alpha=0.7)
        
        ax3.set_title('연간 변동성 (20일 이동)', fontsize=14, fontweight='bold')
        ax3.set_ylabel('연간 변동성 (%)', fontsize=12)
        ax3.legend(fontsize=10)
        ax3.grid(True, alpha=0.3)
        
        # 4. 최대 낙폭
        ax4 = axes[1, 1]
        drawdown_data = pd.DataFrame(metrics['max_drawdowns'], index=[0])
        drawdown_data.plot(kind='bar', ax=ax4, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax4.set_title('최대 낙폭', fontsize=14, fontweight='bold')
        ax4.set_ylabel('최대 낙폭 (%)', fontsize=12)
        ax4.set_xticklabels(drawdown_data.columns, rotation=45)
        ax4.grid(True, alpha=0.3)
        
        # 5. 샤프 비율
        ax5 = axes[2, 0]
        sharpe_data = pd.DataFrame(metrics['sharpe_ratios'], index=[0])
        sharpe_data.plot(kind='bar', ax=ax5, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax5.set_title('샤프 비율', fontsize=14, fontweight='bold')
        ax5.set_ylabel('샤프 비율', fontsize=12)
        ax5.set_xticklabels(sharpe_data.columns, rotation=45)
        ax5.grid(True, alpha=0.3)
        
        # 6. 월별 수익률 히트맵
        ax6 = axes[2, 1]
        monthly_returns = self.portfolio_data.resample('M').last().pct_change() * 100
        monthly_returns = monthly_returns.dropna()
        
        # 히트맵 데이터 준비
        heatmap_data = monthly_returns.T
        im = ax6.imshow(heatmap_data, cmap='RdYlGn', aspect='auto', alpha=0.8)
        
        # 축 레이블 설정
        ax6.set_xticks(range(len(monthly_returns.index)))
        ax6.set_xticklabels([d.strftime('%Y-%m') for d in monthly_returns.index], 
                           rotation=45, ha='right')
        ax6.set_yticks(range(len(heatmap_data.index)))
        ax6.set_yticklabels(heatmap_data.index)
        
        ax6.set_title('월별 수익률 히트맵 (%)', fontsize=14, fontweight='bold')
        
        # 컬러바 추가
        plt.colorbar(im, ax=ax6, label='수익률 (%)')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"종합 분석 그래프가 {save_path}에 저장되었습니다.")
        
        plt.show()
    
    def create_interactive_plot(self):
        """인터랙티브한 Plotly 그래프 생성"""
        try:
            import plotly.graph_objects as go
            from plotly.subplots import make_subplots
            import plotly.express as px
            
            print("인터랙티브한 Plotly 그래프를 생성합니다...")
            
            if self.cumulative_returns is None:
                self.calculate_returns()
            
            # 서브플롯 생성
            fig = make_subplots(
                rows=2, cols=2,
                subplot_titles=('누적 수익률 비교', '정규화된 가격 변화', 
                              '연간 변동성', '월별 수익률 분포'),
                specs=[[{"secondary_y": False}, {"secondary_y": False}],
                       [{"secondary_y": False}, {"secondary_y": False}]]
            )
            
            # 1. 누적 수익률
            for column in self.cumulative_returns.columns:
                fig.add_trace(
                    go.Scatter(x=self.cumulative_returns.index, 
                              y=self.cumulative_returns[column],
                              name=column, mode='lines'),
                    row=1, col=1
                )
            
            # 2. 정규화된 가격
            for column in self.normalized_data.columns:
                fig.add_trace(
                    go.Scatter(x=self.normalized_data.index, 
                              y=self.normalized_data[column],
                              name=column, mode='lines', showlegend=False),
                    row=1, col=2
                )
            
            # 3. 변동성
            if self.volatility_data is not None:
                for column in self.volatility_data.columns:
                    fig.add_trace(
                        go.Scatter(x=self.volatility_data.index, 
                                  y=self.volatility_data[column],
                                  name=column, mode='lines', showlegend=False),
                        row=2, col=1
                    )
            
            # 4. 월별 수익률 분포
            monthly_returns = self.portfolio_data.resample('M').last().pct_change() * 100
            monthly_returns = monthly_returns.dropna()
            
            for column in monthly_returns.columns:
                fig.add_trace(
                    go.Histogram(x=monthly_returns[column], name=column, 
                               opacity=0.7, showlegend=False),
                    row=2, col=2
                )
            
            # 레이아웃 설정
            fig.update_layout(
                title_text="백테스팅 종합 분석 대시보드",
                height=800,
                showlegend=True
            )
            
            # HTML 파일로 저장
            fig.write_html("interactive_backtest_dashboard.html")
            print("인터랙티브 대시보드가 interactive_backtest_dashboard.html에 저장되었습니다.")
            
            fig.show()
            return fig
            
        except ImportError:
            print("Plotly가 설치되지 않았습니다. matplotlib 그래프를 사용합니다.")
            self.plot_comprehensive_analysis()
    
    def generate_advanced_report(self):
        """고급 분석 리포트 생성"""
        if self.cumulative_returns is None:
            self.calculate_returns()
        
        metrics = self.calculate_advanced_metrics()
        
        print("\n" + "="*70)
        print("🚀 고급 백테스팅 분석 리포트")
        print("="*70)
        
        # 기본 수익률 정보
        final_returns = self.cumulative_returns.iloc[-1]
        print(f"\n📊 최종 누적 수익률 (기준일 대비):")
        for asset, return_val in final_returns.items():
            print(f"   {asset:<12}: {return_val:>8.2f}%")
        
        # 연평균 수익률
        years = (self.cumulative_returns.index[-1] - self.cumulative_returns.index[0]).days / 365.25
        annual_returns = final_returns / years
        print(f"\n📅 연평균 수익률 (약 {years:.1f}년):")
        for asset, return_val in annual_returns.items():
            print(f"   {asset:<12}: {return_val:>8.2f}%")
        
        # 변동성 정보
        if self.volatility_data is not None:
            avg_volatility = self.volatility_data.mean()
            print(f"\n📈 평균 연간 변동성:")
            for asset, vol in avg_volatility.items():
                print(f"   {asset:<12}: {vol:>8.2f}%")
        
        # 샤프 비율
        if 'sharpe_ratios' in metrics:
            print(f"\n🎯 샤프 비율 (위험 대비 수익률):")
            for asset, sharpe in metrics['sharpe_ratios'].items():
                print(f"   {asset:<12}: {sharpe:>8.2f}")
        
        # 최대 낙폭
        if 'max_drawdowns' in metrics:
            print(f"\n📉 최대 낙폭 (Maximum Drawdown):")
            for asset, drawdown in metrics['max_drawdowns'].items():
                print(f"   {asset:<12}: {drawdown:>8.2f}%")
        
        # 승자/패자 분석
        winner = final_returns.idxmax()
        loser = final_returns.idxmin()
        print(f"\n🏆 최종 승자: {winner} ({final_returns[winner]:.2f}%)")
        print(f"💔 최종 패자: {loser} ({final_returns[loser]:.2f}%)")
        
        # 투자 권장사항
        print(f"\n💡 투자 인사이트:")
        best_sharpe = max(metrics.get('sharpe_ratios', {}).values()) if metrics.get('sharpe_ratios') else 0
        best_asset = max(metrics.get('sharpe_ratios', {}).items(), key=lambda x: x[1])[0] if metrics.get('sharpe_ratios') else None
        
        if best_asset and best_sharpe > 0.5:
            print(f"   • {best_asset}이(가) 가장 좋은 위험 대비 수익률을 보여줍니다 (샤프 비율: {best_sharpe:.2f})")
        
        if final_returns.max() > 100:
            print(f"   • {winner}은(는) 기준일 대비 {final_returns[winner]:.0f}배 이상의 수익을 달성했습니다")
        
        print("="*70)

def main():
    """메인 실행 함수"""
    print("🚀 고급 백테스팅 프로그램을 시작합니다!")
    print("실제 금융 데이터를 사용하여 종합적인 분석을 수행합니다.\n")
    
    # 분석기 생성
    analyzer = AdvancedBacktestAnalyzer()
    
    try:
        # 데이터 로드 (2000년 10월부터)
        analyzer.load_real_data("2000-10-01")
        
        # 고급 분석 수행
        analyzer.generate_advanced_report()
        
        # 종합 분석 그래프 생성
        print("\n📈 종합 분석 그래프를 생성합니다...")
        analyzer.plot_comprehensive_analysis("comprehensive_analysis.png")
        
        # 인터랙티브 그래프 생성
        print("\n🎯 인터랙티브 그래프를 생성합니다...")
        analyzer.create_interactive_plot()
        
        print("\n✅ 고급 백테스팅 분석이 완료되었습니다!")
        
    except Exception as e:
        print(f"❌ 오류가 발생했습니다: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()


