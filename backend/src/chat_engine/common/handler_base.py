


import weakref
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional, Dict

from chat_engine.data_models.chat_engine_config_data import ChatEngineConfigModel, HandlerBaseConfigModel
from chat_engine.contexts.handler_context import HandlerContext
from chat_engine.contexts.session_context import SessionContext
from chat_engine.data_models.chat_data.chat_data_model import ChatData
from chat_engine.data_models.chat_data_type import ChatDataType


@dataclass
class HandlerBaseInfo:
    name: Optional[str] = None
    config_model: Optional[type[HandlerBaseConfigModel]] = None
    client_session_delegate_class: Optional[type] = None
    load_priority: int = 0

@dataclass
class HandlerDataInfo:
    pass


@dataclass
class HandlerDetail:
    pass


class HandlerBase(ABC):

    def __init__(self):
        self.engine: Optional[weakref.ReferenceType] = None
        self.handler_root: Optional[str] = None

    def on_before_register(self):
        pass

    @abstractmethod
    def get_handler_info(self) -> HandlerBaseInfo:
        pass

    @abstractmethod
    def load(self, engine_config: ChatEngineConfigModel, handler_config: Optional[HandlerBaseConfigModel] = None):
        pass

    @abstractmethod
    def create_context(
        self, session_context: SessionContext,
        handler_config: Optional[HandlerBaseConfigModel] = None
    ):
        pass

    @abstractmethod
    def start_context(
        self, session_context: SessionContext,
        handler_context: HandlerContext
    ):
        pass

    @abstractmethod
    def get_handler_detail(
        self, session_context: SessionContext,
        context: HandlerContext
    ) -> HandlerDetail:
        pass

    @abstractmethod
    def handle(
        self, context: HandlerContext, inputs: ChatData,
        output_definition: Dict[ChatDataType, HandlerDataInfo]
    ):
        pass

    @abstractmethod
    def destroy_context(self, context: HandlerContext):
        pass

    def destroy(self):
        pass
