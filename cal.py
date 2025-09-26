#!/usr/bin/env python3
"""
계산기 상세 설계서 기반 구현
간단한 사칙연산 계산기 애플리케이션
"""

import re
import sys
from typing import Tuple, Union


class Calculator:
    """사칙연산 계산기 클래스"""
    
    def __init__(self):
        self.history = []  # 계산 이력 저장
    
    def parse_expression(self, expression: str) -> Tuple[float, str, float]:
        """
        입력 모듈: 수식을 파싱하여 피연산자와 연산자를 분리
        
        Args:
            expression: 사용자 입력 수식 (예: "2 + 3")
            
        Returns:
            Tuple[float, str, float]: (첫 번째 피연산자, 연산자, 두 번째 피연산자)
            
        Raises:
            ValueError: 잘못된 입력 형식일 때
        """
        # 공백 제거
        expression = expression.strip()
        
        # 정규표현식으로 수식 파싱
        pattern = r'^(\d+(?:\.\d+)?)\s*([+\-*/])\s*(\d+(?:\.\d+)?)$'
        match = re.match(pattern, expression)
        
        if not match:
            raise ValueError("잘못된 수식 형식입니다. 예: '2 + 3'")
        
        operand1 = float(match.group(1))
        operator = match.group(2)
        operand2 = float(match.group(3))
        
        return operand1, operator, operand2
    
    def calculate(self, operand1: float, operator: str, operand2: float) -> float:
        """
        연산 모듈: 사칙연산 로직 수행
        
        Args:
            operand1: 첫 번째 피연산자
            operator: 연산자 (+, -, *, /)
            operand2: 두 번째 피연산자
            
        Returns:
            float: 계산 결과
            
        Raises:
            ZeroDivisionError: 0으로 나누는 경우
            ValueError: 지원하지 않는 연산자
        """
        if operator == '+':
            result = operand1 + operand2
        elif operator == '-':
            result = operand1 - operand2
        elif operator == '*':
            result = operand1 * operand2
        elif operator == '/':
            if operand2 == 0:
                raise ZeroDivisionError("0으로 나눌 수 없습니다.")
            result = operand1 / operand2
        else:
            raise ValueError(f"지원하지 않는 연산자입니다: {operator}")
        
        return result
    
    def display_result(self, expression: str, result: float):
        """
        출력 모듈: 연산 결과를 화면에 출력
        
        Args:
            expression: 입력된 수식
            result: 계산 결과
        """
        print(f"{expression} = {result}")
        self.history.append(f"{expression} = {result}")
    
    def display_error(self, error_message: str):
        """
        출력 모듈: 오류 메시지 출력
        
        Args:
            error_message: 오류 메시지
        """
        print(f"오류: {error_message}")
    
    def process_expression(self, expression: str) -> bool:
        """
        전체 계산 프로세스 처리
        
        Args:
            expression: 사용자 입력 수식
            
        Returns:
            bool: 성공 여부
        """
        try:
            # 1. 입력 모듈: 수식 파싱
            operand1, operator, operand2 = self.parse_expression(expression)
            
            # 2. 연산 모듈: 계산 수행
            result = self.calculate(operand1, operator, operand2)
            
            # 3. 출력 모듈: 결과 출력
            self.display_result(expression, result)
            
            return True
            
        except ValueError as e:
            self.display_error(str(e))
            return False
        except ZeroDivisionError as e:
            self.display_error(str(e))
            return False
        except Exception as e:
            self.display_error(f"예상치 못한 오류가 발생했습니다: {e}")
            return False
    
    def show_history(self):
        """계산 이력 출력"""
        if not self.history:
            print("계산 이력이 없습니다.")
            return
        
        print("\n=== 계산 이력 ===")
        for i, record in enumerate(self.history, 1):
            print(f"{i}. {record}")
        print("================")
    
    def run_interactive(self):
        """대화형 모드 실행"""
        print("=== 사칙연산 계산기 ===")
        print("사용법: 숫자 연산자 숫자 (예: 2 + 3)")
        print("지원 연산자: +, -, *, /")
        print("명령어: 'history' (이력보기), 'quit' (종료)")
        print("=====================")
        
        while True:
            try:
                user_input = input("\n수식을 입력하세요: ").strip()
                
                if user_input.lower() == 'quit':
                    print("계산기를 종료합니다.")
                    break
                elif user_input.lower() == 'history':
                    self.show_history()
                    continue
                elif not user_input:
                    print("수식을 입력해주세요.")
                    continue
                
                # 계산 수행
                self.process_expression(user_input)
                
            except KeyboardInterrupt:
                print("\n\n계산기를 종료합니다.")
                break
            except EOFError:
                print("\n계산기를 종료합니다.")
                break


def run_test_cases():
    """테스트 케이스 실행"""
    print("=== 테스트 케이스 실행 ===")
    
    calculator = Calculator()
    test_cases = [
        "2 + 3",    # 예상 결과: 5
        "10 - 4",   # 예상 결과: 6
        "7 * 8",    # 예상 결과: 56
        "20 / 5",   # 예상 결과: 4
        "5 / 0",    # 예상 결과: 오류 메시지
    ]
    
    for test_case in test_cases:
        print(f"\n테스트: {test_case}")
        calculator.process_expression(test_case)
    
    print("\n=== 테스트 완료 ===")


def main():
    """메인 함수"""
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        # 테스트 모드
        run_test_cases()
    else:
        # 대화형 모드
        calculator = Calculator()
        calculator.run_interactive()


if __name__ == "__main__":
    main()
