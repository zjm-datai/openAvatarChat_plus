











from typing import Dict, Optional
from chat_engine.common.handler_base import HandlerBase, HandlerDataInfo
from src.chat_engine.data_models.chat_engine_config_data import ChatEngineConfigModel


class HandlerAvatartalk(HandlerBase):
    def __init__(self) -> None:

        """Initialize MuseTalk avatar handler."""

        self.processor: Optional[AvatarMuseTalkProcessor] = None
        self.avatar: Optional[MuseAvatarV15] = None

    def load(
        self,
        engine_config: ChatEngineConfigModel,
        handler_config: Optional[AvatarMuseTalkConfig] = None
    ):
        """Load and initialize model and processor, setup ouput data structure."""
        pass

    def handle(
        self,
        context: HandlerContext,
        inputs: ChatData,
        output_definitions: Dict[ChatDataType, HandlerDataInfo]
    ):
        pass
