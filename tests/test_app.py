"""Automated unit and smoke tests for model inference, Grad-CAM, charts, and Gradio UI."""

from __future__ import annotations

import unittest

from PIL import Image

from src.charts import create_benchmark_figure, create_confusion_matrix_figure
from src.config import get_sample_paths, load_model_config, resolve_weights_path
from src.disease_info import DISEASE_PROFILES, get_disease_profile
from src.model import get_classifier
from src.ui.app_layout import build_app


class MangoLeafAppTests(unittest.TestCase):
    """Verify config, model predictions, Grad-CAM generation, charts, and UI construction."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.config = load_model_config()
        cls.classifier = get_classifier()

    def test_config_and_weights_exist(self) -> None:
        self.assertEqual(self.config.model_id, "convnextv2_tiny")
        self.assertEqual(self.config.num_classes, 8)
        self.assertEqual(len(self.config.class_names), 8)
        self.assertTrue(resolve_weights_path().exists())

    def test_disease_profiles_cover_all_classes(self) -> None:
        for class_name in self.config.class_names:
            self.assertIn(class_name, DISEASE_PROFILES)
            profile = get_disease_profile(class_name)
            self.assertTrue(profile.visual_symptoms)
            self.assertTrue(profile.management_steps)

    def test_sample_images_single_prediction_and_gradcam(self) -> None:
        samples = get_sample_paths()
        self.assertEqual(len(samples), 8)
        for sample_path, expected_class in samples:
            with Image.open(sample_path) as img:
                result = self.classifier.predict(img, include_gradcam=True)
            self.assertEqual(result.predicted_class, expected_class)
            self.assertGreater(result.confidence, 0.90)
            self.assertAlmostEqual(sum(result.probabilities.values()), 1.0, places=4)
            self.assertIsNotNone(result.gradcam_image)
            self.assertEqual(result.gradcam_image.size, (336, 336))

    def test_batch_prediction(self) -> None:
        samples = get_sample_paths()
        named = []
        for path, expected in samples:
            with Image.open(path) as img:
                named.append((path.name, img.convert("RGB")))
        batch_results = self.classifier.predict_batch(named)
        self.assertEqual(len(batch_results), 8)
        for (_, expected), (fname, res) in zip(samples, batch_results):
            self.assertTrue(fname.endswith(".png"))
            self.assertEqual(res.predicted_class, expected)
            self.assertIsNone(res.gradcam_image)

    def test_charts_and_gradio_blocks_build(self) -> None:
        fig1 = create_benchmark_figure()
        fig2 = create_confusion_matrix_figure()
        self.assertEqual(len(fig1.axes), 2)
        self.assertGreaterEqual(len(fig2.axes), 1)
        demo = build_app(self.classifier)
        self.assertEqual(demo.title, "Mango Leaf Disease Detection")


if __name__ == "__main__":
    unittest.main()
