from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, Field, FiniteFloat

from gsl_interpolation import GSLInterpolator


app = FastAPI(
    title="Spline Interpolation API",
    description="Interpolacja punktów metodą sklejeń kubicznych"
)


# CORS – umożliwienie komunikacji z frontendem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Inicjalizacja GSL
interpolator = GSLInterpolator()


# Model pojedynczego punktu
class Point(BaseModel):

    x: FiniteFloat
    y: FiniteFloat


# Model żądania
class InterpolationRequest(BaseModel):

    points: list[Point] = Field(min_length=3)

    samples: int = Field(
        default=300,
        ge=2,
        le=5000
    )


@app.get("/")
def home():

    return {
        "message": "Spline Interpolation API"
    }


@app.post("/interpolate")
def interpolate(request: InterpolationRequest):

    try:

        points = [
            (point.x, point.y)
            for point in request.points
        ]

        result = interpolator.interpolate(
            points,
            request.samples
        )

        return result

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
