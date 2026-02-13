#include <pybind11/pybind11.h>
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
    
    double distance(const Point3D& other) const {
        double dx = x - other.x;
        double dy = y - other.y;
        double dz = z - other.z;
        return sqrt(dx*dx + dy*dy + dz*dz);
    }
    
    double magnitude() const {
        return sqrt(x*x + y*y + z*z);
    }
    
    void print() const {
        cout << "(" << x << ", " << y << ", " << z << ")" << endl;
    }
};

PYBIND11_MODULE(point3d, m) {
    pybind11::class_<Point3D>(m, "Point3D")
        .def(pybind11::init<double, double, double>(), 
             pybind11::arg("x") = 0, 
             pybind11::arg("y") = 0, 
             pybind11::arg("z") = 0)
        .def("getX", &Point3D::getX)
        .def("getY", &Point3D::getY)
        .def("getZ", &Point3D::getZ)
        .def("setX", &Point3D::setX)
        .def("setY", &Point3D::setY)
        .def("setZ", &Point3D::setZ)
        .def("distance", &Point3D::distance)
        .def("magnitude", &Point3D::magnitude)
        .def("print", &Point3D::print);
}
