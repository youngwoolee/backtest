#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
백테스팅 프로그램 실행 스크립트
사용자가 쉽게 백테스팅을 실행할 수 있도록 도와줍니다.
"""

import sys
import os

def print_banner():
    """프로그램 배너 출력"""
    print("=" * 60)
    print("🚀 백테스팅 프로그램")
    print("2000년 10월부터 현재까지의 주식 수익률 분석")
    print("=" * 60)

def print_menu():
    """메뉴 출력"""
    print("\n📋 실행할 프로그램을 선택하세요:")
    print("1. 기본 백테스팅 (샘플 데이터)")
    print("2. 고급 백테스팅 (실제 데이터)")
    print("3. 패키지 설치 확인")
    print("4. 종료")
    print("-" * 40)

def check_packages():
    """필요한 패키지 설치 확인"""
    print("🔍 필요한 패키지 설치 상태를 확인합니다...")
    
    required_packages = [
        'pandas', 'numpy', 'matplotlib', 'plotly', 
        'yfinance', 'finance-datareader', 'seaborn'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (설치 필요)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  설치되지 않은 패키지: {', '.join(missing_packages)}")
        print("다음 명령어로 설치하세요:")
        print(f"pip install {' '.join(missing_packages)}")
        print("\n또는 requirements.txt를 사용하세요:")
        print("pip install -r requirements.txt")
    else:
        print("\n✅ 모든 필요한 패키지가 설치되어 있습니다!")
    
    return len(missing_packages) == 0

def run_basic_backtest():
    """기본 백테스팅 실행"""
    print("\n🚀 기본 백테스팅을 시작합니다...")
    try:
        import backtest_main
        backtest_main.main()
    except ImportError as e:
        print(f"❌ 오류: {e}")
        print("backtest_main.py 파일을 찾을 수 없습니다.")
    except Exception as e:
        print(f"❌ 실행 중 오류 발생: {e}")

def run_advanced_backtest():
    """고급 백테스팅 실행"""
    print("\n🚀 고급 백테스팅을 시작합니다...")
    try:
        import advanced_backtest
        advanced_backtest.main()
    except ImportError as e:
        print(f"❌ 오류: {e}")
        print("advanced_backtest.py 파일을 찾을 수 없습니다.")
    except Exception as e:
        print(f"❌ 실행 중 오류 발생: {e}")

def main():
    """메인 실행 함수"""
    print_banner()
    
    while True:
        print_menu()
        
        try:
            choice = input("선택하세요 (1-4): ").strip()
            
            if choice == '1':
                run_basic_backtest()
            elif choice == '2':
                run_advanced_backtest()
            elif choice == '3':
                check_packages()
            elif choice == '4':
                print("\n👋 백테스팅 프로그램을 종료합니다. 감사합니다!")
                break
            else:
                print("❌ 잘못된 선택입니다. 1-4 중에서 선택해주세요.")
                
        except KeyboardInterrupt:
            print("\n\n👋 프로그램이 중단되었습니다.")
            break
        except Exception as e:
            print(f"❌ 예상치 못한 오류가 발생했습니다: {e}")
        
        input("\n계속하려면 Enter를 누르세요...")

if __name__ == "__main__":
    main()


