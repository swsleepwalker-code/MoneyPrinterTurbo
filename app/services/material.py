import os
import random
from pathlib import Path
from typing import List

from app.models.schema import MaterialInfo

LOCAL_MATERIAL_EXTENSIONS = (".mp4", ".mov", ".webm", ".mkv")


def get_local_materials(
    audio_length: float,
    local_dir: str = "assets/local_materials",
    min_clip_duration: float = 4.0,
) -> List[MaterialInfo]:
    """Ambil klip video lokal untuk mengisi durasi target tanpa API Pexels."""
    base_path = Path(local_dir)
    if not base_path.exists() or not base_path.is_dir():
        raise FileNotFoundError(
            f"Folder aset lokal tidak ditemukan: {base_path.resolve()}"
        )

    files = sorted(
        [
            p
            for p in base_path.rglob("*")
            if p.is_file() and p.suffix.lower() in LOCAL_MATERIAL_EXTENSIONS
        ]
    )
    if not files:
        raise RuntimeError(
            f"Tidak ada file video ({', '.join(LOCAL_MATERIAL_EXTENSIONS)}) di {local_dir}"
        )

    materials: List[MaterialInfo] = []
    total_duration = 0.0
    pool = files.copy()

    # Ulangi daftar file (shuffle per putaran) agar durasi mencukupi audio_length
    while total_duration < max(audio_length, min_clip_duration):
        random.shuffle(pool)
        for clip_path in pool:
            item = MaterialInfo()
            item.provider = "local"
            item.url = str(clip_path.resolve())
            item.duration = min_clip_duration
            materials.append(item)
            total_duration += min_clip_duration
            if total_duration >= audio_length:
                break

    return materials
