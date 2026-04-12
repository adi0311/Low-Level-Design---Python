# text, image - modalities
# orchestrator to manage them - portrait/landscape, different image gen models, text models
# chat interface - generate post <>
# models APIs are abstract.
# n images in insta post, x character limit


# chat interface -> input in text(string) -> first get the intent()
# intent() -> image (might need text)

# image and text
# poll for their content, we should have a way to send in chunks(text), base64url for image
# API -> respond with 200
# poll_for_content() -> getting the text and image

# service side
# image -> sync call to image model
# ImageModel -> generate()
# TextModel -> yield_content()
# returns text in bits
# poll_for_content -> return { text: None/<>, images: [] }

# kept a state -> useEffect -> text and image -> update and render.
class IntentModel:
    def __init__():
        pass
    def get_intent(self, input: str) -> List[]:
        return ["Image", "Text"]

class TextGenerateModel:
    def __init__():
        pass
    def generate_text(self, input: str) -> str:
        return { status: 200, text: "This is the generated content", statusText: "passed" }

class ImageGenerateModel:
    def __init__():
        pass
    def generate_images(self, input: str) -> str:
        return { status: 200, images: ["S3_URL_1", "S3_URL_2"], statusText: "passed" }

class ContentGeneration:
    def __init__(self):
        self.generated_text_map, self.generated_images_map = dict(), dict()

    def generate_content(user_input: str, request_id: str):
        get_intent_of_user = intent_model.get_intent()
        if "Text" in get_intent_of_user:
            self.generated_text_map[request_id] = text_model.generate_text(user_input)
        if "Image" in get_intent_of_user:
            self.generated_images_map[request_id] = image_model.generate_images(user_input)
        return True

    def poll_for_content(request_id: str):
        response_object = {
            text: "",
            images: [],
            imageStatus: "processing",
            textStatus: "processing"
        }
        if request_id in self.generated_text_map and self.generated_text_map[request_id] != {}:
            if self.generated_text_map[request_id].status == 200:
                response_object[text] = self.generated_text_map[request_id].text
            response_object[text] = self.generated_images_map[request_id].statusText
        if request_id in self.generated_images_map and self.generated_images_map[request_id] != []:
            if self.generated_images_map[request_id].status == 200:
                response_object[images] = self.generated_images_map[request_id]
            response_object[text] = self.generated_images_map[request_id].statusText
        return response_object

intent_model = IntentModel()
text_model = TextGenerateModel()
image_model = ImageGenerateModel()
