"""A small technical drawing kernel shared by the engineering tools.

It draws ISO 128 lines, ISO 129 dimensions, centre lines, standard hatching,
support symbols and title blocks, and places every text where it touches no
other text and crosses as few lines as possible.
"""

from .drawing import Box, Drawing, polygon_area, text_size
from .numbers import NumberFormat, pt, tikz
from .scales import choose_scale, paper_factor, physical, stacked_views, picture_scale, scale_fraction, scale_label, text_factor

__all__ = ["Box", "Drawing", "NumberFormat", "polygon_area", "text_size", "pt", "tikz", "choose_scale",
           "paper_factor", "scale_fraction", "scale_label"]
