#include <stdio.h>
#include <math.h>
#include <unistd.h>

int main()
{
    int height = 20;
    int width = 60;
    double phase = 0;
    
    while(1)
    {
        // 화면 초기화 (ANSI 코드)
        printf("\033[2J\033[H");
        
        // sin 파형 출력
        for(int y = 0; y < height; y++)
        {
            for(int x = 0; x < width; x++)
            {
                // sin 함수로 y값 계산
                double sinValue = sin(x * 0.1 + phase);
                int sinPos = (int)((sinValue + 1) * height / 2);
                
                if(y == sinPos)
                {
                    printf("*");
                }
                else
                {
                    printf(" ");
                }
            }
            printf("\n");
        }
        
        
        phase += 0.0;
        usleep(100000);  // 0.1초 대기
    }
    
    
    return 0;
}