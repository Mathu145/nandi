# Śrī Rudram: Inhalte aus namakam_content.py und camakam_content.py.
import namakam_content, camakam_content
C = {**{"n" + k: v for k, v in namakam_content.C.items()}, **{"c" + k: v for k, v in camakam_content.C.items()}}
