from typing import Literal

from pydantic import BaseModel, Field


class ActOption(BaseModel):
    id: str
    title: str


class PersonCandidate(BaseModel):
    id: str
    name: str
    alias: str | None = None


class ActSelectPrompt(BaseModel):
    type: Literal["act_select"] = "act_select"
    label: str
    recommended_id: str | None = Field(default=None, alias="recommendedId")
    options: list[ActOption] = Field(default_factory=list)

    model_config = {"populate_by_name": True}


class PersonDisambiguatePrompt(BaseModel):
    type: Literal["person_disambiguate"] = "person_disambiguate"
    mention: str
    candidates: list[PersonCandidate] = Field(default_factory=list)
    allow_create: bool = Field(default=True, alias="allowCreate")

    model_config = {"populate_by_name": True}


class MetaConfirmPrompt(BaseModel):
    type: Literal["meta_confirm"] = "meta_confirm"
    fields: list[Literal["date", "place", "featured"]] = Field(default_factory=list)


AgentPrompt = ActSelectPrompt | PersonDisambiguatePrompt | MetaConfirmPrompt


class AgentDraft(BaseModel):
    title: str = Field(default="", max_length=160)
    date: str = ""
    date_precision: Literal["year", "month", "day", ""] = Field(
        default="", alias="datePrecision"
    )
    place: str = Field(default="", max_length=80)
    happened: str = ""
    felt: str = ""
    later: str = ""
    raw_transcript: str = Field(default="", alias="rawTranscript")
    suggested_act_id: str | None = Field(default=None, alias="suggestedActId")
    suggested_person_ids: list[str] = Field(default_factory=list, alias="suggestedPersonIds")
    tags: list[str] = Field(default_factory=list)
    featured: bool = False

    model_config = {"populate_by_name": True}


class AgentOrganizeResponse(BaseModel):
    """POST /api/agent/organize 强约束响应契约（前后台双 Agent 协议 v1）。"""

    mode: Literal["quick_record", "companion_chat", "companion_wrapup"]
    reply: str
    draft: AgentDraft | None = None
    prompts: list[AgentPrompt] = Field(default_factory=list)
