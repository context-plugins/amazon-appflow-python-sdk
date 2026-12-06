from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_connector_profile_properties import CustomConnectorProfileProperties, CustomConnectorProfilePropertiesDict
from .datadog_connector_profile_properties import (
    DatadogConnectorProfileProperties,
    DatadogConnectorProfilePropertiesDict,
)
from .dynatrace_connector_profile_properties import (
    DynatraceConnectorProfileProperties,
    DynatraceConnectorProfilePropertiesDict,
)
from .infor_nexus_connector_profile_properties import (
    InforNexusConnectorProfileProperties,
    InforNexusConnectorProfilePropertiesDict,
)
from .marketo_connector_profile_properties import (
    MarketoConnectorProfileProperties,
    MarketoConnectorProfilePropertiesDict,
)
from .pardot_connector_profile_properties import PardotConnectorProfileProperties, PardotConnectorProfilePropertiesDict
from .redshift_connector_profile_properties import (
    RedshiftConnectorProfileProperties,
    RedshiftConnectorProfilePropertiesDict,
)
from .salesforce_connector_profile_properties import (
    SalesforceConnectorProfileProperties,
    SalesforceConnectorProfilePropertiesDict,
)
from .sapo_data_connector_profile_properties import (
    SapoDataConnectorProfileProperties,
    SapoDataConnectorProfilePropertiesDict,
)
from .service_now_connector_profile_properties import (
    ServiceNowConnectorProfileProperties,
    ServiceNowConnectorProfilePropertiesDict,
)
from .slack_connector_profile_properties import SlackConnectorProfileProperties, SlackConnectorProfilePropertiesDict
from .snowflake_connector_profile_properties import (
    SnowflakeConnectorProfileProperties,
    SnowflakeConnectorProfilePropertiesDict,
)
from .veeva_connector_profile_properties import VeevaConnectorProfileProperties, VeevaConnectorProfilePropertiesDict
from .zendesk_connector_profile_properties import (
    ZendeskConnectorProfileProperties,
    ZendeskConnectorProfilePropertiesDict,
)


class ConnectorProfileProperties(SdkBaseModel):
    amplitude: Optional[dict[str, Any]] = Field(default=UNSET, alias="Amplitude")
    datadog: Optional[DatadogConnectorProfileProperties] = Field(default=UNSET, alias="Datadog")
    dynatrace: Optional[DynatraceConnectorProfileProperties] = Field(default=UNSET, alias="Dynatrace")
    google_analytics: Optional[dict[str, Any]] = Field(default=UNSET, alias="GoogleAnalytics")
    honeycode: Optional[dict[str, Any]] = Field(default=UNSET, alias="Honeycode")
    infor_nexus: Optional[InforNexusConnectorProfileProperties] = Field(default=UNSET, alias="InforNexus")
    marketo: Optional[MarketoConnectorProfileProperties] = Field(default=UNSET, alias="Marketo")
    redshift: Optional[RedshiftConnectorProfileProperties] = Field(default=UNSET, alias="Redshift")
    salesforce: Optional[SalesforceConnectorProfileProperties] = Field(default=UNSET, alias="Salesforce")
    service_now: Optional[ServiceNowConnectorProfileProperties] = Field(default=UNSET, alias="ServiceNow")
    singular: Optional[dict[str, Any]] = Field(default=UNSET, alias="Singular")
    slack: Optional[SlackConnectorProfileProperties] = Field(default=UNSET, alias="Slack")
    snowflake: Optional[SnowflakeConnectorProfileProperties] = Field(default=UNSET, alias="Snowflake")
    trendmicro: Optional[dict[str, Any]] = Field(default=UNSET, alias="Trendmicro")
    veeva: Optional[VeevaConnectorProfileProperties] = Field(default=UNSET, alias="Veeva")
    zendesk: Optional[ZendeskConnectorProfileProperties] = Field(default=UNSET, alias="Zendesk")
    sapo_data: Optional[SapoDataConnectorProfileProperties] = Field(default=UNSET, alias="SAPOData")
    custom_connector: Optional[CustomConnectorProfileProperties] = Field(default=UNSET, alias="CustomConnector")
    pardot: Optional[PardotConnectorProfileProperties] = Field(default=UNSET, alias="Pardot")


class ConnectorProfilePropertiesDict(TypedDict):
    amplitude: NotRequired[dict[str, Any]]
    datadog: NotRequired[DatadogConnectorProfilePropertiesDict]
    dynatrace: NotRequired[DynatraceConnectorProfilePropertiesDict]
    google_analytics: NotRequired[dict[str, Any]]
    honeycode: NotRequired[dict[str, Any]]
    infor_nexus: NotRequired[InforNexusConnectorProfilePropertiesDict]
    marketo: NotRequired[MarketoConnectorProfilePropertiesDict]
    redshift: NotRequired[RedshiftConnectorProfilePropertiesDict]
    salesforce: NotRequired[SalesforceConnectorProfilePropertiesDict]
    service_now: NotRequired[ServiceNowConnectorProfilePropertiesDict]
    singular: NotRequired[dict[str, Any]]
    slack: NotRequired[SlackConnectorProfilePropertiesDict]
    snowflake: NotRequired[SnowflakeConnectorProfilePropertiesDict]
    trendmicro: NotRequired[dict[str, Any]]
    veeva: NotRequired[VeevaConnectorProfilePropertiesDict]
    zendesk: NotRequired[ZendeskConnectorProfilePropertiesDict]
    sapo_data: NotRequired[SapoDataConnectorProfilePropertiesDict]
    custom_connector: NotRequired[CustomConnectorProfilePropertiesDict]
    pardot: NotRequired[PardotConnectorProfilePropertiesDict]
