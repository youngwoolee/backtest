#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
백테스팅 프로그램 - 주식 수익률 비교 분석
2000년 10월부터 현재까지의 삼성전자, SK하이닉스, KOSPI200 수익률 비교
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

class BacktestAnalyzer:
    def __init__(self):
        """백테스팅 분석기 초기화"""
        self.portfolio_data = None
        self.normalized_data = None
        self.cumulative_returns = None
        
    def load_sample_data(self):
        """샘플 데이터 생성 (실제 데이터가 없을 때 사용)"""
        print("샘플 데이터를 생성합니다...")
        
        # 2000년 10월부터 2024년까지의 날짜 생성
        start_date = pd.Timestamp('2000-10-01')
        end_date = pd.Timestamp('2024-12-31')
        dates = pd.date_range(start=start_date, end=end_date, freq='D')
        
        # 주말 제거 (거래일만)
        dates = dates[dates.weekday < 5]
        
        # 삼성전자 가격 시뮬레이션 (2000년 10월 기준 10000원)
        np.random.seed(42)
        samsung_prices = [10000]
        for i in range(1, len(dates)):
            # 일일 수익률 (평균 0.0005, 표준편차 0.02)
            daily_return = np.random.normal(0.0005, 0.02)
            new_price = samsung_prices[-1] * (1 + daily_return)
            samsung_prices.append(max(new_price, 100))  # 최소 100원
        
        # SK하이닉스 가격 시뮬레이션 (2000년 10월 기준 8000원)
        hynix_prices = [8000]
        for i in range(1, len(dates)):
            daily_return = np.random.normal(0.0006, 0.025)
            new_price = hynix_prices[-1] * (1 + daily_return)
            hynix_prices.append(max(new_price, 100))
        
        # KOSPI200 지수 시뮬레이션 (2000년 10월 기준 1000점)
        kospi_prices = [1000]
        for i in range(1, len(dates)):
            daily_return = np.random.normal(0.0004, 0.015)
            new_price = kospi_prices[-1] * (1 + daily_return)
            kospi_prices.append(max(new_price, 100))
        
        # 데이터프레임 생성
        self.portfolio_data = pd.DataFrame({
            'Date': dates,
            'Samsung': samsung_prices,
            'SK_Hynix': hynix_prices,
            'KOSPI200': kospi_prices
        })
        
        self.portfolio_data.set_index('Date', inplace=True)
        print(f"데이터 로드 완료: {len(self.portfolio_data)} 거래일")
        return self.portfolio_data
    
    def calculate_returns(self):
        """수익률 계산"""
        if self.portfolio_data is None:
            raise ValueError("먼저 데이터를 로드해주세요.")
        
        print("수익률을 계산합니다...")
        
        # 기준일(2000년 10월 첫 거래일) 주가로 정규화
        self.normalized_data = self.portfolio_data / self.portfolio_data.iloc[0]
        
        # 누적 수익률 계산 (정규화된 값 - 1) * 100
        self.cumulative_returns = (self.normalized_data - 1) * 100
        
        print("수익률 계산 완료!")
        return self.cumulative_returns
    
    def plot_static_comparison(self, save_path=None):
        """정적 비교 그래프 생성"""
        if self.cumulative_returns is None:
            self.calculate_returns()
        
        plt.figure(figsize=(15, 10))
        
        # 메인 수익률 비교 그래프
        plt.subplot(2, 1, 1)
        for column in self.cumulative_returns.columns:
            plt.plot(self.cumulative_returns.index, self.cumulative_returns[column], 
                    label=column, linewidth=2)
        
        plt.title('2000년 10월 기준 누적 수익률 비교', fontsize=16, fontweight='bold')
        plt.ylabel('누적 수익률 (%)', fontsize=12)
        plt.legend(fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.axhline(y=0, color='black', linestyle='--', alpha=0.5)
        
        # 최종 수익률 표시
        final_returns = self.cumulative_returns.iloc[-1]
        for i, (asset, return_val) in enumerate(final_returns.items()):
            plt.annotate(f'{asset}: {return_val:.1f}%', 
                        xy=(self.cumulative_returns.index[-1], return_val),
                        xytext=(10, 0), textcoords='offset points',
                        fontsize=10, fontweight='bold')
        
        # 가격 변화 그래프
        plt.subplot(2, 1, 2)
        for column in self.normalized_data.columns:
            plt.plot(self.normalized_data.index, self.normalized_data[column], 
                    label=column, linewidth=2)
        
        plt.title('2000년 10월 기준 가격 변화 (기준일 = 1.0)', fontsize=16, fontweight='bold')
        plt.ylabel('정규화된 가격', fontsize=12)
        plt.xlabel('날짜', fontsize=12)
        plt.legend(fontsize=12)
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"그래프가 {save_path}에 저장되었습니다.")
        
        plt.show()
    
    def create_animated_plot(self, save_path=None):
        """움직이는 그래프 생성 (영상용)"""
        if self.cumulative_returns is None:
            self.calculate_returns()
        
        print("움직이는 그래프를 생성합니다...")
        
        # 애니메이션을 위한 프레임 수 설정
        total_days = len(self.cumulative_returns)
        frames = min(200, total_days)  # 최대 200프레임
        
        # 프레임별로 데이터 샘플링
        step = max(1, total_days // frames)
        animation_data = self.cumulative_returns.iloc[::step]
        
        fig, ax = plt.subplots(figsize=(15, 8))
        
        # 초기 그래프 설정
        ax.set_xlim(animation_data.index[0], animation_data.index[-1])
        ax.set_ylim(self.cumulative_returns.min().min() - 10, 
                    self.cumulative_returns.max().max() + 10)
        ax.set_title('2000년 10월 기준 누적 수익률 변화', fontsize=16, fontweight='bold')
        ax.set_ylabel('누적 수익률 (%)', fontsize=12)
        ax.set_xlabel('날짜', fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.axhline(y=0, color='black', linestyle='--', alpha=0.5)
        
        # 범례 추가
        lines = []
        labels = []
        colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
        
        for i, column in enumerate(animation_data.columns):
            line, = ax.plot([], [], color=colors[i], linewidth=3, label=column)
            lines.append(line)
            labels.append(column)
        
        ax.legend(fontsize=12)
        
        # 애니메이션 함수
        def animate(frame):
            current_data = animation_data.iloc[:frame+1]
            
            for i, column in enumerate(animation_data.columns):
                lines[i].set_data(current_data.index, current_data[column])
            
            # 제목에 현재 날짜 표시
            if frame < len(current_data):
                current_date = current_data.index[frame].strftime('%Y년 %m월 %d일')
                ax.set_title(f'2000년 10월 기준 누적 수익률 변화 - {current_date}', 
                           fontsize=16, fontweight='bold')
            
            return lines
        
        # 애니메이션 생성
        from matplotlib.animation import FuncAnimation
        anim = FuncAnimation(fig, animate, frames=len(animation_data), 
                           interval=100, blit=False, repeat=True)
        
        if save_path:
            # GIF로 저장
            anim.save(save_path, writer='pillow', fps=10)
            print(f"애니메이션이 {save_path}에 저장되었습니다.")
        
        plt.show()
        return anim
    
    def generate_summary_report(self):
        """요약 리포트 생성"""
        if self.cumulative_returns is None:
            self.calculate_returns()
        
        print("\n" + "="*60)
        print("📊 백테스팅 결과 요약 리포트")
        print("="*60)
        
        # 최종 수익률
        final_returns = self.cumulative_returns.iloc[-1]
        print(f"\n🎯 최종 누적 수익률 (2000년 10월 기준):")
        for asset, return_val in final_returns.items():
            print(f"   {asset}: {return_val:>8.2f}%")
        
        # 최고 수익률
        max_returns = self.cumulative_returns.max()
        print(f"\n📈 기간 중 최고 수익률:")
        for asset, return_val in max_returns.items():
            print(f"   {asset}: {return_val:>8.2f}%")
        
        # 최저 수익률
        min_returns = self.cumulative_returns.min()
        print(f"\n📉 기간 중 최저 수익률:")
        for asset, return_val in min_returns.items():
            print(f"   {asset}: {return_val:>8.2f}%")
        
        # 연평균 수익률
        years = (self.cumulative_returns.index[-1] - self.cumulative_returns.index[0]).days / 365.25
        annual_returns = final_returns / years
        print(f"\n📅 연평균 수익률 (약 {years:.1f}년):")
        for asset, return_val in annual_returns.items():
            print(f"   {asset}: {return_val:>8.2f}%")
        
        # 승자/패자 분석
        winner = final_returns.idxmax()
        loser = final_returns.idxmin()
        print(f"\n🏆 최종 승자: {winner} ({final_returns[winner]:.2f}%)")
        print(f"💔 최종 패자: {loser} ({final_returns[loser]:.2f}%)")
        
        print("="*60)

def main():
    """메인 실행 함수"""
    print("🚀 백테스팅 프로그램을 시작합니다!")
    print("2000년 10월부터 현재까지의 주식 수익률을 분석합니다.\n")
    
    # 분석기 생성
    analyzer = BacktestAnalyzer()
    
    try:
        # 데이터 로드
        analyzer.load_sample_data()
        
        # 수익률 계산
        analyzer.calculate_returns()
        
        # 요약 리포트 생성
        analyzer.generate_summary_report()
        
        # 정적 그래프 생성
        print("\n📈 정적 비교 그래프를 생성합니다...")
        analyzer.plot_static_comparison("static_comparison.png")
        
        # 움직이는 그래프 생성
        print("\n🎬 움직이는 그래프를 생성합니다...")
        analyzer.create_animated_plot("animated_returns.gif")
        
        print("\n✅ 백테스팅 분석이 완료되었습니다!")
        
    except Exception as e:
        print(f"❌ 오류가 발생했습니다: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()


