from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.amplitude import AmplitudeOrStr
from .enums.custom_connector import CustomConnectorOrStr
from .enums.datadog import DatadogOrStr
from .enums.dynatrace import DynatraceOrStr
from .enums.google_analytics import GoogleAnalyticsOrStr
from .enums.infor_nexus import InforNexusOrStr
from .enums.marketo import MarketoOrStr
from .enums.pardot import PardotOrStr
from .enums.s3 import S3OrStr
from .enums.salesforce import SalesforceOrStr
from .enums.sapo_data import SapoDataOrStr
from .enums.service_now import ServiceNowOrStr
from .enums.singular import SingularOrStr
from .enums.slack import SlackOrStr
from .enums.trendmicro import TrendmicroOrStr
from .enums.veeva import VeevaOrStr
from .enums.zendesk import ZendeskOrStr


class ConnectorOperator(SdkBaseModel):
    amplitude: Optional[AmplitudeOrStr] = Field(default=UNSET, alias="Amplitude")
    """The operation to be performed on the provided Amplitude source fields."""

    datadog: Optional[DatadogOrStr] = Field(default=UNSET, alias="Datadog")
    """The operation to be performed on the provided Datadog source fields."""

    dynatrace: Optional[DynatraceOrStr] = Field(default=UNSET, alias="Dynatrace")
    """The operation to be performed on the provided Dynatrace source fields."""

    google_analytics: Optional[GoogleAnalyticsOrStr] = Field(default=UNSET, alias="GoogleAnalytics")
    """The operation to be performed on the provided Google Analytics source fields."""

    infor_nexus: Optional[InforNexusOrStr] = Field(default=UNSET, alias="InforNexus")
    """The operation to be performed on the provided Infor Nexus source fields."""

    marketo: Optional[MarketoOrStr] = Field(default=UNSET, alias="Marketo")
    """The operation to be performed on the provided Marketo source fields."""

    s3: Optional[S3OrStr] = Field(default=UNSET, alias="S3")
    """The operation to be performed on the provided Amazon S3 source fields."""

    salesforce: Optional[SalesforceOrStr] = Field(default=UNSET, alias="Salesforce")
    """The operation to be performed on the provided Salesforce source fields."""

    service_now: Optional[ServiceNowOrStr] = Field(default=UNSET, alias="ServiceNow")
    """The operation to be performed on the provided ServiceNow source fields."""

    singular: Optional[SingularOrStr] = Field(default=UNSET, alias="Singular")
    """The operation to be performed on the provided Singular source fields."""

    slack: Optional[SlackOrStr] = Field(default=UNSET, alias="Slack")
    """The operation to be performed on the provided Slack source fields."""

    trendmicro: Optional[TrendmicroOrStr] = Field(default=UNSET, alias="Trendmicro")
    """The operation to be performed on the provided Trend Micro source fields."""

    veeva: Optional[VeevaOrStr] = Field(default=UNSET, alias="Veeva")
    """The operation to be performed on the provided Veeva source fields."""

    zendesk: Optional[ZendeskOrStr] = Field(default=UNSET, alias="Zendesk")
    """The operation to be performed on the provided Zendesk source fields."""

    sapo_data: Optional[SapoDataOrStr] = Field(default=UNSET, alias="SAPOData")
    """The operation to be performed on the provided SAPOData source fields."""

    custom_connector: Optional[CustomConnectorOrStr] = Field(default=UNSET, alias="CustomConnector")
    """Operators supported by the custom connector."""

    pardot: Optional[PardotOrStr] = Field(default=UNSET, alias="Pardot")
    """The operation to be performed on the provided Salesforce Pardot source fields."""


class ConnectorOperatorDict(TypedDict):
    amplitude: NotRequired[AmplitudeOrStr]
    datadog: NotRequired[DatadogOrStr]
    dynatrace: NotRequired[DynatraceOrStr]
    google_analytics: NotRequired[GoogleAnalyticsOrStr]
    infor_nexus: NotRequired[InforNexusOrStr]
    marketo: NotRequired[MarketoOrStr]
    s3: NotRequired[S3OrStr]
    salesforce: NotRequired[SalesforceOrStr]
    service_now: NotRequired[ServiceNowOrStr]
    singular: NotRequired[SingularOrStr]
    slack: NotRequired[SlackOrStr]
    trendmicro: NotRequired[TrendmicroOrStr]
    veeva: NotRequired[VeevaOrStr]
    zendesk: NotRequired[ZendeskOrStr]
    sapo_data: NotRequired[SapoDataOrStr]
    custom_connector: NotRequired[CustomConnectorOrStr]
    pardot: NotRequired[PardotOrStr]
