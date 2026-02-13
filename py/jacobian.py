import sympy

def calculate_jacobian_symbolic():
    # 1. 변수 정의
    r, theta = sympy.symbols('r theta')

    # 2. 함수(벡터장) 정의
    # x = r * cos(theta), y = r * sin(theta)
    f = sympy.Matrix([r * sympy.cos(theta), r * sympy.sin(theta)])

    # 3. 변수 리스트 정의
    v = sympy.Matrix([r, theta])

    # 4. 야코비안 행렬 계산
    jacobian_matrix = f.jacobian(v)

    # 5. 결과 출력
    print("--- 함수 벡터 f ---")
    print(f)
    print("\n--- 야코비안 행렬 J ---")
    sympy.pprint(jacobian_matrix) # 예쁘게 출력

    # 6. 행렬식(Determinant) 계산 (좌표 변환의 부피 확대율)
    det_j = jacobian_matrix.det()
    print("\n--- 야코비안 행렬식 (det(J)) ---")
    print(sympy.simplify(det_j))

if __name__ == "__main__":
    calculate_jacobian_symbolic()