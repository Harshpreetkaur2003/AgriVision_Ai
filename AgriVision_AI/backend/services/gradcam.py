
from functools import lru_cache
import base64
from io import BytesIO

import cv2
import numpy as np
import tensorflow as tf
from PIL import Image


def image_to_base64(image_array):
    image = Image.fromarray(
        image_array.astype(np.uint8)
    )

    buffer = BytesIO()
    image.save(buffer, format="PNG")

    return base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")


def generate_gradcam(
    model,
    preprocessed_image,
    original_rgb,
    class_index
):
    try:
        # Get the trained MobileNetV2 backbone
        base_model = model.get_layer(
            "mobilenetv2_1.00_224"
        )

        # Extract final convolutional activation
        feature_extractor = tf.keras.Model(
            inputs=base_model.input,
            outputs=base_model.get_layer(
                "out_relu"
            ).output
        )

        # Calculate Grad-CAM gradients
        with tf.GradientTape() as tape:

            conv_outputs = feature_extractor(
                preprocessed_image,
                training=False
            )

            tape.watch(conv_outputs)

            # Pass features through the original classifier head
            x = model.get_layer(
                "global_average_pooling2d"
            )(conv_outputs)

            x = model.get_layer(
                "dropout"
            )(x, training=False)

            predictions = model.get_layer(
                "dense"
            )(x)

            class_score = predictions[:, class_index]

        gradients = tape.gradient(
            class_score,
            conv_outputs
        )

        if gradients is None:
            raise ValueError(
                "Grad-CAM gradients could not be calculated."
            )

        # Average gradients across spatial dimensions
        pooled_gradients = tf.reduce_mean(
            gradients,
            axis=(0, 1, 2)
        )

        feature_maps = conv_outputs[0]

        # Weighted combination of feature maps
        heatmap = tf.reduce_sum(
            feature_maps * pooled_gradients,
            axis=-1
        )

        heatmap = tf.maximum(heatmap, 0)

        heatmap = tf.math.divide_no_nan(
            heatmap,
            tf.reduce_max(heatmap)
        )

        heatmap = heatmap.numpy()

        # Resize heatmap to original image dimensions
        height, width = original_rgb.shape[:2]

        heatmap = cv2.resize(
            heatmap,
            (width, height),
            interpolation=cv2.INTER_CUBIC
        )

        heatmap = np.uint8(
            np.clip(heatmap * 255, 0, 255)
        )

        # Apply colour map
        colored_heatmap = cv2.applyColorMap(
            heatmap,
            cv2.COLORMAP_JET
        )

        colored_heatmap = cv2.cvtColor(
            colored_heatmap,
            cv2.COLOR_BGR2RGB
        )

        # Blend original image and heatmap
        overlay = cv2.addWeighted(
            original_rgb.astype(np.uint8),
            0.55,
            colored_heatmap,
            0.45,
            0
        )

        return {
            "available": True,
            "method": "Grad-CAM",
            "target_layer": "out_relu",
            "heatmap": image_to_base64(
                colored_heatmap
            ),
            "overlay": image_to_base64(
                overlay
            ),
            "message": (
                "Highlighted regions indicate image areas "
                "that influenced the selected class prediction."
            )
        }

    except Exception as error:

        return {
            "available": False,
            "error": str(error)
        }
