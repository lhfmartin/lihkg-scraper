import json
import os

from .dao import Dao
from models import ArtifactMetadata


class ThreadDao(Dao):
    def __init__(self, output_folder_path: str, artifact_metadata: ArtifactMetadata):
        super().__init__(output_folder_path, artifact_metadata)

    def save_topic(self, thread_data: dict) -> None:
        with open(
            os.path.join(self.artifact_folder_path, "topic.json"),
            "w+",
            encoding="utf-8",
        ) as f:
            json.dump(thread_data, f, ensure_ascii=False)
            f.write("\n")

    def load_topic(self) -> dict:
        with open(
            os.path.join(self.artifact_folder_path, "topic.json"), "r", encoding="utf-8"
        ) as f:
            topic = json.load(f)
        return topic

    def save_messages(self, messages: list[dict]) -> None:
        with open(
            os.path.join(self.artifact_folder_path, "messages.json"),
            "w+",
            encoding="utf-8",
        ) as f:
            json.dump(messages, f, ensure_ascii=False)
            f.write("\n")

    def load_messages(self) -> list[dict]:
        with open(
            os.path.join(self.artifact_folder_path, "messages.json"),
            "r",
            encoding="utf-8",
        ) as f:
            messages = json.load(f)
        return messages

    def save_image_mappings(self, image_mappings: dict) -> None:
        with open(
            os.path.join(self.artifact_folder_path, "images.json"),
            "w+",
            encoding="utf-8",
        ) as f:
            json.dump(image_mappings, f, ensure_ascii=False)
            f.write("\n")
