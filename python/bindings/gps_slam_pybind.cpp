#include "slam_entry.h"

#include <pybind11/pybind11.h>

namespace py = pybind11;

PYBIND11_MODULE(gps_slam_cpp, m)
{
    m.doc() = "Python bindings for GPS-SLAM C++ backend";

    m.def("run_slam", &run_slam_with_config,
          py::arg("config_path"),
          R"pbdoc(
Run the C++ GPS-SLAM pipeline from a YAML config path.

Args:
    config_path: Path to a YAML config file.

Returns:
    int: Process return code (0 if success).
)pbdoc");
}
