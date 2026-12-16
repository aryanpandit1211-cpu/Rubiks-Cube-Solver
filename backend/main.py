
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
from typing import Dict
import base64
import binascii
import kociemba
import cv2
import numpy as np

app = FastAPI(title="Rubik's Cube Solver")

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_FILE = BASE_DIR / "frontend" / "index.html"

FACE_ORDER = ["U", "R", "F", "D", "L", "B"]
EXPECTED_COUNTS = {face: 9 for face in FACE_ORDER}


class CubeInput(BaseModel):
    faces: Dict[str, list[str]]


class FaceImagesInput(BaseModel):
    images: Dict[str, str]


@app.get("/")
def home():
    if not FRONTEND_FILE.exists():
        return {"error": "frontend/index.html was not found"}
    return FileResponse(FRONTEND_FILE)


def validate_faces(faces):
    if set(faces.keys()) != set(FACE_ORDER):
        return "All six faces (U, R, F, D, L, B) are required."

    for face in FACE_ORDER:
        if len(faces[face]) != 9:
            return f"Face {face} must contain exactly 9 stickers."

        for colour in faces[face]:
            if colour not in FACE_ORDER:
                return f"Invalid colour '{colour}' on face {face}."

    counts = {colour: 0 for colour in FACE_ORDER}

    for face in FACE_ORDER:
        for colour in faces[face]:
            counts[colour] += 1

    if counts != EXPECTED_COUNTS:
        return f"Invalid colour counts: {counts}. Each colour must appear 9 times."

    for face in FACE_ORDER:
        if faces[face][4] != face:
            return f"The centre sticker of face {face} must be {face}."

    return None


def decode_image(data_url):
    try:
        if "," in data_url:
            data_url = data_url.split(",", 1)[1]

        image_bytes = base64.b64decode(data_url, validate=True)
        array = np.frombuffer(image_bytes, dtype=np.uint8)
        image = cv2.imdecode(array, cv2.IMREAD_COLOR)

        if image is None:
            raise ValueError("Image could not be decoded.")

        return image

    except (ValueError, binascii.Error) as error:
        raise ValueError(f"Invalid image data: {error}")


def get_sticker_samples(image):
    height, width = image.shape[:2]

    if height < 100 or width < 100:
        raise ValueError("Captured image is too small.")

    # Crop the central 70% of the image.
    x1 = int(width * 0.15)
    x2 = int(width * 0.85)
    y1 = int(height * 0.15)
    y2 = int(height * 0.85)

    cropped = image[y1:y2, x1:x2]

    cell_h = cropped.shape[0] // 3
    cell_w = cropped.shape[1] // 3

    samples = []

    for row in range(3):
        for col in range(3):
            cell = cropped[
                row * cell_h:(row + 1) * cell_h,
                col * cell_w:(col + 1) * cell_w
            ]

            # Sample the inner portion of each cell.
            ch, cw = cell.shape[:2]

            inner = cell[
                int(ch * 0.30):int(ch * 0.70),
                int(cw * 0.30):int(cw * 0.70)
            ]

            lab = cv2.cvtColor(inner, cv2.COLOR_BGR2LAB)
            average = np.mean(lab, axis=(0, 1))

            samples.append(average)

    return samples


@app.post("/detect")
def detect_colours(data: FaceImagesInput):

    if set(data.images.keys()) != set(FACE_ORDER):
        return {
            "success": False,
            "error": "Please capture all six faces: U, R, F, D, L, B."
        }

    try:
        all_samples = {}
        centre_samples = {}

        # Read images and extract sticker colours.
        for face in FACE_ORDER:
            image = decode_image(data.images[face])
            samples = get_sticker_samples(image)

            all_samples[face] = samples
            centre_samples[face] = samples[4]

        # Use centre stickers as colour references.
        reference_colours = centre_samples

        detected_faces = {}

        for face in FACE_ORDER:
            detected = []

            for index, sample in enumerate(all_samples[face]):

                # The centre sticker identifies the face.
                if index == 4:
                    detected.append(face)
                    continue

                distances = {}

                for colour in FACE_ORDER:
                    reference = reference_colours[colour]
                    distance = np.linalg.norm(sample - reference)
                    distances[colour] = distance

                closest_colour = min(
                    distances,
                    key=distances.get
                )

                detected.append(closest_colour)

            detected_faces[face] = detected

        # Count all detected stickers.
        counts = {colour: 0 for colour in FACE_ORDER}

        for face in FACE_ORDER:
            for colour in detected_faces[face]:
                counts[colour] += 1

        if counts != EXPECTED_COUNTS:
            return {
                "success": False,
                "error": "Colour detection produced an invalid colour count.",
                "counts": counts,
                "expected_counts": EXPECTED_COUNTS,
                "faces": detected_faces
            }

        return {
            "success": True,
            "message": "All six faces detected successfully.",
            "faces": detected_faces,
            "counts": counts
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }


@app.post("/solve")
def solve_cube(data: CubeInput):

    error = validate_faces(data.faces)

    if error:
        return {
            "success": False,
            "error": error
        }

    cube = "".join(
        "".join(data.faces[face])
        for face in FACE_ORDER
    )

    try:
        solved_cube = "".join(face * 9 for face in FACE_ORDER)

        if cube == solved_cube:
            solution = ""
        else:
            solution = kociemba.solve(cube)

        moves = solution.split() if solution else []

        return {
            "success": True,
            "cube_string": cube,
            "move_count": len(moves),
            "solution": solution,
            "explained_moves": moves,
            "description": (
                "Cube is already solved."
                if not moves
                else "Solution generated successfully."
            )
        }

    except Exception as error:
        return {
            "success": False,
            "error": (
                "Could not solve this cube. Check the face order, "
                "face orientation and captured colours."
            ),
            "details": str(error)
        }


@app.get("/health")
def health():
    return {
        "status": "running",
        "message": "Rubik's Cube Solver API is working."
    }
