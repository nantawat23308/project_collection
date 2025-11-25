from pathlib import Path
import face_recognition
import pickle
from collections import Counter
from PIL import Image, ImageDraw, ImageFont

DEFAULT_ENCODINGS_PATH = Path("output/encode.pk1")
UNKNOW_FILE1 = "validation/naom_643ec6bfb4f06.jpg"
UNKNOW_FILE2 = "validation/billie_eilish_kenneth_cappello-finneas_matty_vogel_wide-ebad.jpg"

BOUNDING_BOX_COLOR = "red"
TEXT_COLOR = "white"

Path("training").mkdir(exist_ok=True)
Path("output").mkdir(exist_ok=True)
Path("validation").mkdir(exist_ok=True)


def encode_known_faces(model: str = 'hog', encodings_location: Path = DEFAULT_ENCODINGS_PATH) -> None:
    names = []
    encodings = []
    for filepath in Path("training").glob("*/*"):
        name = filepath.parent.name
        image = face_recognition.load_image_file(filepath)

        face_locations = face_recognition.face_locations(image, model=model)
        face_encodings = face_recognition.face_encodings(image, face_locations)

        for encoding in face_encodings:
            names.append(name)
            encodings.append(encoding)

    name_encodings = {"names": names, "encodings": encodings}
    # print(name_encodings)
    with encodings_location.open(mode="wb") as f:
        pickle.dump(name_encodings, f)


def recognize_faces(image_location: str, model: str = "hog", encodings_location: Path = DEFAULT_ENCODINGS_PATH,) \
        -> None:
    with encodings_location.open(mode="rb") as f:
        loaded_encodings = pickle.load(f)

    input_image = face_recognition.load_image_file(image_location)

    input_face_locations = face_recognition.face_locations(input_image, model=model)
    input_face_encodings = face_recognition.face_encodings(input_image, input_face_locations)

    pillow_image = Image.fromarray(input_image)
    draw = ImageDraw.Draw(pillow_image)

    for bounding_box, unknown_encoding in zip(input_face_locations, input_face_encodings):
        name = _recognize_face(unknown_encoding, loaded_encodings)
        if not name:
            name = "Unknown"
        # print(name, bounding_box)
        print(f'{bounding_box} name: {name}')
        _display_face(draw, bounding_box, name)
    # del draw
    pillow_image.show()


def _recognize_face(unknown_encoding, loaded_encodings):
    boolean_matches = face_recognition.compare_faces(loaded_encodings["encodings"], unknown_encoding)
    votes = Counter(
        name for match, name in zip(boolean_matches, loaded_encodings["names"]) if match
    )

    if votes:
        return votes.most_common(1)[0][0]


def _display_face(draw, bounding_box, name):
    top, right, bottom, left = bounding_box
    # draw box
    draw.rectangle(((left, top), (right, bottom)), outline=BOUNDING_BOX_COLOR, width=5)

    # text box
    text_left, text_top, text_right, text_bottom = draw.textbbox((left, bottom), name)

    draw.rectangle(
        ((text_left, text_top), (text_right+10, text_bottom+10)),
        fill="red",
        outline="red",
    )

    draw.text(
        (text_left+5, text_top+5),
        name,
        fill="white",
        font=ImageFont.truetype(font="arial.ttf", size=12),
    )


def validate(model: str = "hog"):
    for filepath in Path("validation").rglob("*"):
        if filepath.is_file():
            recognize_faces(
                image_location=str(filepath.absolute()), model=model
            )

# Removed recognize_faces("unknown.jpg")


if __name__ == '__main__':
    encode_known_faces()
    # recognize_faces(UNKNOW_FILE1)
    validate()
