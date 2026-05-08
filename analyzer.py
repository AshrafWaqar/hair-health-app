import cv2
import numpy as np


class HairAnalyzer:
    def analyze(self, image_path: str) -> dict:
        image = cv2.imread(image_path)

        if image is None:
            raise ValueError("Could not read image. Please upload a valid image.")

        image = cv2.resize(image, (600, 600))
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

        oiliness = self._detect_oiliness(hsv)
        dryness = self._detect_dryness(gray, lab)
        density = self._detect_density(gray)
        dandruff = self._detect_dandruff(image)
        damage = self._detect_damage(gray)

        return {
            "oiliness": oiliness,
            "dryness": dryness,
            "density": density,
            "dandruff": dandruff,
            "damage": damage
        }

    def _detect_oiliness(self, hsv):
        value = hsv[:, :, 2]
        saturation = hsv[:, :, 1]
        shiny_pixels = np.logical_and(value > 210, saturation < 90)
        score = np.mean(shiny_pixels) * 300
        return int(np.clip(score, 0, 100))

    def _detect_dryness(self, gray, lab):
        contrast = np.std(gray)
        l_channel = lab[:, :, 0]
        dullness = 100 - (np.mean(l_channel) / 255 * 100)
        score = (dullness * 0.6) + (contrast * 0.4)
        return int(np.clip(score, 0, 100))

    def _detect_density(self, gray):
        edges = cv2.Canny(gray, 60, 160)
        edge_density = np.mean(edges > 0) * 100
        score = edge_density * 3
        return int(np.clip(score, 0, 100))

    def _detect_dandruff(self, image):
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        white_pixels = (
            (rgb[:, :, 0] > 200) &
            (rgb[:, :, 1] > 200) &
            (rgb[:, :, 2] > 200)
        )
        score = np.mean(white_pixels) * 500
        return int(np.clip(score, 0, 100))

    def _detect_damage(self, gray):
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        edges = cv2.Canny(gray, 80, 180)
        edge_score = np.mean(edges > 0) * 250
        texture_score = min(laplacian_var / 10, 100)
        score = (edge_score * 0.6) + (texture_score * 0.4)
        return int(np.clip(score, 0, 100))