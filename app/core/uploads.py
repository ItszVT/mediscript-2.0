"""Shared limits for untrusted prescription image uploads."""
from __future__ import annotations

from fastapi import HTTPException, UploadFile

from app.core.config import settings

_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp"}


async def read_image_upload(file: UploadFile) -> bytes:
    """Validate metadata before materialising an image in application memory."""
    if file.content_type not in _IMAGE_TYPES:
        raise HTTPException(415, "Upload a PNG, JPEG, or WebP image.")
    if file.size is not None and file.size > settings.max_upload_bytes:
        raise HTTPException(413, "Image is too large.")
    data = await file.read(settings.max_upload_bytes + 1)
    if not data:
        raise HTTPException(400, "Empty file.")
    if len(data) > settings.max_upload_bytes:
        raise HTTPException(413, "Image is too large.")
    return data
