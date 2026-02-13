#include <iostream>
#include <cmath>
using namespace std;

class Point3D {
    double x, y, z;
    
public:
    Point3D(double x = 0, double y = 0, double z = 0) 
        : x(x), y(y), z(z) {}
    
    double getX() const { return x; }
    double getY() const { return y; }
    double getZ() const { return z; }
    
    void setX(double val) { x = val; }
    void setY(double val) { y = val; }
    void setZ(double val) { z = val; }
    
    // 두 점 사이의 거리 계산
    double distance(const Point3D& other) const {
        double dx = x - other.x;
        double dy = y - other.y;
        double dz = z - other.z;
        return sqrt(dx*dx + dy*dy + dz*dz);
    }
    
    // 원점으로부터의 거리
    double magnitude() const {
        return sqrt(x*x + y*y + z*z);
    }
    
    // 점의 정보 출력
    void print() const {
        cout << "(" << x << ", " << y << ", " << z << ")" << endl;
    }
};

int main()
{
    printf("쏘리쏘리...\n");
}
