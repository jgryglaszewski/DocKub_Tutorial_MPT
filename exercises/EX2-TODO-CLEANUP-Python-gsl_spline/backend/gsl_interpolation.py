import ctypes
import ctypes.util
import numpy as np


class GSLInterpolator:

    def __init__(self):

        gsl_path = ctypes.util.find_library("gsl")

        if not gsl_path:
            raise RuntimeError("Nie znaleziono biblioteki GSL")

        self.gsl = ctypes.CDLL(gsl_path)

        self._configure_functions()

    def _configure_functions(self):

        gsl = self.gsl

        # Pobranie typu interpolacji cspline
        self.cspline = ctypes.c_void_p.in_dll(
            gsl,
            "gsl_interp_cspline"
        )

        # gsl_spline_alloc
        gsl.gsl_spline_alloc.argtypes = [
            ctypes.c_void_p,
            ctypes.c_size_t
        ]

        gsl.gsl_spline_alloc.restype = ctypes.c_void_p

        # gsl_spline_init
        gsl.gsl_spline_init.argtypes = [
            ctypes.c_void_p,
            ctypes.POINTER(ctypes.c_double),
            ctypes.POINTER(ctypes.c_double),
            ctypes.c_size_t
        ]

        gsl.gsl_spline_init.restype = ctypes.c_int

        # gsl_spline_eval
        gsl.gsl_spline_eval.argtypes = [
            ctypes.c_void_p,
            ctypes.c_double,
            ctypes.c_void_p
        ]

        gsl.gsl_spline_eval.restype = ctypes.c_double

        # gsl_interp_accel_alloc
        gsl.gsl_interp_accel_alloc.argtypes = []
        gsl.gsl_interp_accel_alloc.restype = ctypes.c_void_p

        # gsl_spline_free
        gsl.gsl_spline_free.argtypes = [
            ctypes.c_void_p
        ]

        # gsl_interp_accel_free
        gsl.gsl_interp_accel_free.argtypes = [
            ctypes.c_void_p
        ]

    def interpolate(self, points, samples=300):

        if len(points) < 3:
            raise ValueError(
                "Interpolacja wymaga minimum 3 punktów"
            )

        # Sortowanie punktów względem x
        points = sorted(points, key=lambda p: p[0])

        x = np.array(
            [p[0] for p in points],
            dtype=np.float64
        )

        y = np.array(
            [p[1] for p in points],
            dtype=np.float64
        )

        # Wartości x muszą być unikalne
        if np.any(np.diff(x) <= 0):
            raise ValueError(
                "Współrzędne x muszą być unikalne"
            )

        n = len(x)

        x_ptr = x.ctypes.data_as(
            ctypes.POINTER(ctypes.c_double)
        )

        y_ptr = y.ctypes.data_as(
            ctypes.POINTER(ctypes.c_double)
        )

        spline = None
        accel = None

        try:

            # Alokacja interpolatora
            spline = self.gsl.gsl_spline_alloc(
                self.cspline,
                n
            )

            if not spline:
                raise RuntimeError(
                    "Nie udało się zaalokować interpolatora"
                )

            # Inicjalizacja interpolacji
            status = self.gsl.gsl_spline_init(
                spline,
                x_ptr,
                y_ptr,
                n
            )

            if status != 0:
                raise RuntimeError(
                    f"Błąd inicjalizacji GSL: {status}"
                )

            # Akcelerator wyszukiwania przedziałów
            accel = self.gsl.gsl_interp_accel_alloc()

            if not accel:
                raise RuntimeError(
                    "Nie udało się zaalokować akceleratora"
                )

            # Generowanie punktów wykresu
            x_new = np.linspace(
                x[0],
                x[-1],
                samples
            )

            y_new = np.empty(
                samples,
                dtype=np.float64
            )

            for i, xi in enumerate(x_new):

                y_new[i] = self.gsl.gsl_spline_eval(
                    spline,
                    float(xi),
                    accel
                )

            return {
                "x": x_new.tolist(),
                "y": y_new.tolist()
            }

        finally:

            # Zwolnienie pamięci GSL
            if accel:
                self.gsl.gsl_interp_accel_free(accel)

            if spline:
                self.gsl.gsl_spline_free(spline)
