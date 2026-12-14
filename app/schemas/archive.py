from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class MediaRef(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    id: str
    name: str
    kind: Literal["photo", "video", "attachment"]
    original: str = Field(pattern=r"^[a-f0-9]{64}$")
    preview: str = ""
    preview_type: Literal["", "image/webp", "image/png", "image/jpeg"] = Field(
        default="", alias="previewType"
    )
    visible: bool = True
    caption: str = ""


class SelfProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = ""
    bio: str = ""
    birthday: str = ""
    avatar: MediaRef | None = None


class ArchiveMeta(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    title: str
    fictional: bool = False
    created_at: str = Field(alias="createdAt")
    root_sort_mode: Literal["date", "manual"] = Field(default="date", alias="rootSortMode")
    migrated_privacy: bool = Field(default=False, alias="migratedPrivacy")
    person_categories: list[str] | None = Field(default=None, alias="personCategories")
    person_category_colors: dict[str, str] | None = Field(
        default=None, alias="personCategoryColors"
    )
    self_profile: SelfProfile | None = Field(default=None, alias="self")


class ActRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    id: str
    title: str
    start: str = ""
    end: str = ""
    summary: str = ""
    order: float = 0
    sort_mode: Literal["date", "manual"] = Field(default="date", alias="sortMode")


class SceneRecord(ActRecord):
    act_id: str | None = Field(default=None, alias="actId")


class BeatStory(BaseModel):
    model_config = ConfigDict(extra="forbid")

    happened: str = ""
    felt: str = ""
    later: str = ""


class BeatRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    id: str
    title: str
    act_id: str | None = Field(default=None, alias="actId")
    scene_id: str | None = Field(default=None, alias="sceneId")
    date: str = ""
    place: str = ""
    order: float = 0
    story: BeatStory = Field(default_factory=BeatStory)
    source_text: str = Field(default="", alias="sourceText")
    people: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    media: list[MediaRef] = Field(default_factory=list)
    featured: bool = False
    source: Literal["desk", "quick", "agent", "import-v060"] = "desk"
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    on_timeline: bool | None = Field(default=None, alias="onTimeline")


class PersonRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    name: str
    aliases: list[str] = Field(default_factory=list)
    categories: list[str] = Field(default_factory=list)
    role: str = ""
    view: str = ""
    hobbies: str = ""
    birthday: str = ""
    contact: str = ""
    avatar: MediaRef | None = None
    starred: bool = False


class ArchiveDocument(BaseModel):
    """汐迹 · Tidetrace 档案数据模型 v1（100% 兼容 lifeline-archive v1）。"""

    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    format: Literal["lifeline-archive"] = "lifeline-archive"
    version: Literal[1] = 1
    archive_id: str = Field(alias="archiveId")
    rev: int = Field(ge=0)
    saved_at: str = Field(default="", alias="savedAt")
    meta: ArchiveMeta
    acts: list[ActRecord] = Field(default_factory=list)
    scenes: list[SceneRecord] = Field(default_factory=list)
    beats: list[BeatRecord] = Field(default_factory=list)
    persons: list[PersonRecord] = Field(default_factory=list)
