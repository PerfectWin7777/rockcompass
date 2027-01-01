"""Specification of the ``optics`` tool.

A figure is one ``scene``, chosen by its ``type``:

* ``lenses``: an optical bench with one or more thin lenses, an object (or a
  source at infinity) and the characteristic rays, traced through the whole
  system;
* ``mirror``: a plane, concave or convex mirror with an object and its image;
* ``refraction``: a ray meeting the plane boundary between two media;
* ``prism``: one or more rays through a triangular prism.

Every position and every image is computed in Python with the laws of
geometrical optics (paraxial for lenses and spherical mirrors), so the figure
and its facts agree.
"""

from typing import Annotated, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from .._base import Anchor, Color, FigureSpec, Spec

Id = Annotated[str, Field(min_length=1, max_length=40, pattern=r"^[A-Za-z][A-Za-z0-9_']*$")]
Pair = Tuple[float, float]


class OpticsConfig(Spec):
    x_range: Optional[Pair] = Field(None, description="Visible x interval. Computed from the scene when omitted.")
    y_range: Optional[Pair] = Field(None, description="Visible y interval. Computed from the scene when omitted.")
    width: float = Field(14.0, gt=2, le=40, description="Width of the figure in centimetres, used when 'scale' is not given.")
    scale: Optional[float] = Field(None, gt=0, le=10, description="Centimetres per unit of length. Overrides 'width'.")
    y_scale: float = Field(1.0, gt=0, le=10, description="Stretches the vertical direction, to show small objects.")
    unit: str = Field("cm", max_length=12, description="Unit of every length of the scene, for the facts.")
    grid: bool = Field(False, description="Light grid, one line per unit.")
    decimals: int = Field(2, ge=0, le=6, description="Decimals of the numbers written on the figure.")


class Text(Spec):
    text: str = Field(..., max_length=200, description="Free text; math goes between dollars.")
    at: Pair
    anchor: Anchor = Field("center", max_length=20)
    color: Color = Field("black", max_length=40)


class Dimension(Spec):
    between: Pair = Field(..., description="Two abscissas on the axis.")
    text: str = Field(..., max_length=80, description="Text of the dimension; math between dollars.")
    y: float = Field(-1.0, description="Height of the dimension line.")


# ---------------------------------------------------------------- lenses
class Lens(Spec):
    id: Id
    kind: Literal["converging", "diverging"]
    focal_length: float = Field(..., gt=0, description="Size of the focal length |f'|; the sign follows 'kind'.")
    at: float = Field(0.0, description="Abscissa of the optical centre O.")
    height: Optional[float] = Field(None, gt=0, description="Height of the lens symbol. Fits the rays when omitted.")
    label: Optional[str] = Field(None, max_length=40, description="Name written above the lens, e.g. 'L_1'.")
    center_label: Optional[str] = Field("O", max_length=20)
    focus_labels: Tuple[str, str] = Field(("F", "F'"), description="Names of the object and image focal points.")
    show_foci: bool = True
    show_double_foci: bool = Field(False, description="Also mark the points at twice the focal length.")
    focal_planes: bool = Field(False, description="Dotted focal planes through F and F'.")


class LensObject(Spec):
    at: float = Field(..., description="Abscissa of the foot A of the object.")
    height: float = Field(..., description="Height of the object AB; negative points downwards.")
    labels: Tuple[str, str] = ("A", "B")


class SourceAtInfinity(Spec):
    angle: float = Field(..., gt=-60, lt=60, description="Angle in degrees under which the source is seen; positive "
                         "when the top of the source is above the axis.")


class Rays(Spec):
    parallel: bool = Field(True, description="The ray from B parallel to the axis.")
    center: bool = Field(True, description="The ray from B through the optical centre.")
    focus: bool = Field(False, description="The ray from B through the object focal point.")
    arrows: bool = Field(True, description="Arrows showing the direction of the light.")
    construction_points: bool = Field(False, description="Mark where the rays meet the first lens.")
    colors: Tuple[Color, Color, Color] = Field(("red", "orange!90!black", "teal"),
                                         description="Colours of the parallel, centre and focal rays.")


class Images(Spec):
    show: bool = True
    labels: Optional[List[Tuple[str, str]]] = Field(
        None, description="Names of the image formed by each lens. Default: A' B' for one lens, A_1 B_1, A_2 B_2... "
        "for several, the last one A' B'.")
    projection_lines: bool = Field(False, description="Dotted lines from the top of each image to the axis and to the "
                                   "lens.")
    color: Color = Field("green!50!black", max_length=40)


class LensesScene(Spec):
    type: Literal["lenses"] = "lenses"
    lenses: List[Lens] = Field(..., min_length=1, max_length=6)
    object: Optional[LensObject] = None
    source_at_infinity: Optional[SourceAtInfinity] = None
    object_color: Color = Field("blue", max_length=40)
    rays: Rays = Field(default_factory=Rays)
    images: Images = Field(default_factory=Images)
    exercise_mode: bool = Field(False, description="Draw only the axis, the lenses, their foci and the object.")
    axis_label: Optional[str] = Field(None, max_length=20, description="Name of the optical axis, e.g. '\\Delta'.")
    dimensions: List[Dimension] = Field(default_factory=list, max_length=12)
    texts: List[Text] = Field(default_factory=list, max_length=20)

    @model_validator(mode="after")
    def _check(self) -> "LensesScene":
        problems = []
        if (self.object is None) == (self.source_at_infinity is None):
            problems.append("give either an 'object' or a 'source_at_infinity'"
                            + (", not both" if self.object is not None else ""))
        ids = [lens.id for lens in self.lenses]
        if len(set(ids)) != len(ids):
            problems.append("two lenses have the same id")
        xs = [lens.at for lens in self.lenses]
        if any(b <= a for a, b in zip(xs, xs[1:])):
            problems.append("list the lenses from left to right, at different abscissas")
        if self.object is not None and self.object.at >= xs[0]:
            problems.append("the object must be on the left of the first lens (the light goes from left to right)")
        if self.object is not None and self.object.height == 0:
            problems.append("the object needs a height")
        if self.images.labels is not None and len(self.images.labels) != len(self.lenses):
            problems.append(f"'images.labels' needs one pair of names per lens ({len(self.lenses)})")
        if problems:
            raise ValueError("; ".join(problems))
        return self


# ---------------------------------------------------------------- mirror
class MirrorScene(Spec):
    type: Literal["mirror"] = "mirror"
    kind: Literal["plane", "concave", "convex"]
    focal_length: Optional[float] = Field(None, gt=0, description="Size of the focal length of a spherical mirror.")
    at: float = Field(0.0, description="Abscissa of the vertex S of the mirror.")
    height: Optional[float] = Field(None, gt=0, description="Height of the mirror symbol. Fits the rays when omitted.")
    object: LensObject
    object_color: Color = Field("blue", max_length=40)
    labels: Tuple[str, str, str] = Field(("S", "F", "C"), description="Names of the vertex, the focal point and the "
                                         "centre.")
    image_labels: Tuple[str, str] = ("A'", "B'")
    image_color: Color = Field("green!50!black", max_length=40)
    rays: List[Literal["parallel", "center", "focus", "vertex"]] = Field(
        ["parallel", "center"], description="Characteristic rays from B. A plane mirror uses two rays from B in any case."
    )
    arrows: bool = True
    exercise_mode: bool = False
    show_image: bool = True
    texts: List[Text] = Field(default_factory=list, max_length=20)

    @model_validator(mode="after")
    def _check(self) -> "MirrorScene":
        if self.kind != "plane" and self.focal_length is None:
            raise ValueError(f"a {self.kind} mirror needs a 'focal_length'")
        if self.kind == "plane" and self.focal_length is not None:
            raise ValueError("a plane mirror has no focal length")
        if self.object.at >= self.at:
            raise ValueError("the object must be in front of the mirror, on its left")
        if self.object.height == 0:
            raise ValueError("the object needs a height")
        return self


# ---------------------------------------------------------------- refraction
class Medium(Spec):
    index: float = Field(..., ge=1.0, le=5.0, description="Refractive index n.")
    label: Optional[str] = Field(None, max_length=60, description="Name of the medium, e.g. 'air' or 'water'.")
    fill: Optional[Color] = Field(None, max_length=40, description="Background colour of the medium.")


class RefractionScene(Spec):
    type: Literal["refraction"] = "refraction"
    first: Medium = Field(..., description="Medium of the incident ray (above the boundary).")
    second: Medium = Field(..., description="Medium below the boundary.")
    incidence: float = Field(..., ge=0, lt=90, description="Angle of incidence in degrees, from the normal.")
    from_side: Literal["left", "right"] = Field("left", description="Side the incident ray comes from.")
    length: float = Field(3.0, gt=0, le=20, description="Length of each drawn ray.")
    show_reflected: bool = Field(False, description="Also draw the reflected ray (always drawn for total internal "
                                 "reflection).")
    show_normal: bool = True
    angle_labels: Tuple[str, str] = Field(("i_1", "i_2"), description="Names of the angles of incidence and of "
                                          "refraction. An empty name writes the value in degrees.")
    reflection_label: str = Field("r", max_length=40, description="Name of the angle of reflection, when the "
                                  "reflected ray is drawn; empty writes the value.")
    point_label: Optional[str] = Field("I", max_length=20, description="Name of the point of incidence.")
    texts: List[Text] = Field(default_factory=list, max_length=20)


# ---------------------------------------------------------------- prism
class PrismRay(Spec):
    index: float = Field(..., ge=1.0, le=5.0, description="Index of the prism for this ray (its colour).")
    color: Color = Field("red", max_length=40)
    label: Optional[str] = Field(None, max_length=40)


class PrismScene(Spec):
    type: Literal["prism"] = "prism"
    apex_angle: float = Field(..., gt=0, lt=120, description="Apex angle A of the prism, in degrees.")
    index: float = Field(1.5, ge=1.0, le=5.0, description="Refractive index of the prism.")
    incidence: float = Field(..., gt=-90, lt=90, description="Angle of incidence on the first face, in degrees, "
                             "from the normal; positive when the ray comes from below the normal.")
    side: float = Field(5.0, gt=0, le=30, description="Length of the two faces that meet at the apex.")
    entry: float = Field(0.5, gt=0, lt=1, description="Where the ray meets the first face, as a fraction from the "
                         "apex.")
    rays: List[PrismRay] = Field(default_factory=list, max_length=8,
                                 description="Several rays of different indices (dispersion). Default: one ray of "
                                 "index 'index'.")
    show_normals: bool = True
    show_angles: bool = Field(True, description="Mark the angles of incidence and emergence, and the deviation.")
    angle_labels: Tuple[str, str, str] = Field(("i", "i'", "D"), description="Names of the angles of incidence, of "
                                               "emergence and of deviation; an empty name writes the value.")
    apex_label: Optional[str] = Field("A", max_length=20)
    fill: Color = Field("cyan!8", max_length=40)
    texts: List[Text] = Field(default_factory=list, max_length=20)


Scene = Annotated[Union[LensesScene, MirrorScene, RefractionScene, PrismScene], Field(discriminator="type")]


class OpticsSpec(FigureSpec):
    config: OpticsConfig = Field(default_factory=OpticsConfig)
    scene: Scene
