from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amplitude_source_properties import AmplitudeSourceProperties, AmplitudeSourcePropertiesDict
from .custom_connector_source_properties import CustomConnectorSourceProperties, CustomConnectorSourcePropertiesDict
from .datadog_source_properties import DatadogSourceProperties, DatadogSourcePropertiesDict
from .dynatrace_source_properties import DynatraceSourceProperties, DynatraceSourcePropertiesDict
from .google_analytics_source_properties import GoogleAnalyticsSourceProperties, GoogleAnalyticsSourcePropertiesDict
from .infor_nexus_source_properties import InforNexusSourceProperties, InforNexusSourcePropertiesDict
from .marketo_source_properties import MarketoSourceProperties, MarketoSourcePropertiesDict
from .pardot_source_properties import PardotSourceProperties, PardotSourcePropertiesDict
from .s3_source_properties import S3SourceProperties, S3SourcePropertiesDict
from .salesforce_source_properties import SalesforceSourceProperties, SalesforceSourcePropertiesDict
from .sapo_data_source_properties import SapoDataSourceProperties, SapoDataSourcePropertiesDict
from .service_now_source_properties import ServiceNowSourceProperties, ServiceNowSourcePropertiesDict
from .singular_source_properties import SingularSourceProperties, SingularSourcePropertiesDict
from .slack_source_properties import SlackSourceProperties, SlackSourcePropertiesDict
from .trendmicro_source_properties import TrendmicroSourceProperties, TrendmicroSourcePropertiesDict
from .veeva_source_properties import VeevaSourceProperties, VeevaSourcePropertiesDict
from .zendesk_source_properties import ZendeskSourceProperties, ZendeskSourcePropertiesDict


class SourceConnectorProperties(SdkBaseModel):
    amplitude: Optional[AmplitudeSourceProperties] = Field(default=UNSET, alias="Amplitude")
    datadog: Optional[DatadogSourceProperties] = Field(default=UNSET, alias="Datadog")
    dynatrace: Optional[DynatraceSourceProperties] = Field(default=UNSET, alias="Dynatrace")
    google_analytics: Optional[GoogleAnalyticsSourceProperties] = Field(default=UNSET, alias="GoogleAnalytics")
    infor_nexus: Optional[InforNexusSourceProperties] = Field(default=UNSET, alias="InforNexus")
    marketo: Optional[MarketoSourceProperties] = Field(default=UNSET, alias="Marketo")
    s3: Optional[S3SourceProperties] = Field(default=UNSET, alias="S3")
    salesforce: Optional[SalesforceSourceProperties] = Field(default=UNSET, alias="Salesforce")
    service_now: Optional[ServiceNowSourceProperties] = Field(default=UNSET, alias="ServiceNow")
    singular: Optional[SingularSourceProperties] = Field(default=UNSET, alias="Singular")
    slack: Optional[SlackSourceProperties] = Field(default=UNSET, alias="Slack")
    trendmicro: Optional[TrendmicroSourceProperties] = Field(default=UNSET, alias="Trendmicro")
    veeva: Optional[VeevaSourceProperties] = Field(default=UNSET, alias="Veeva")
    zendesk: Optional[ZendeskSourceProperties] = Field(default=UNSET, alias="Zendesk")
    sapo_data: Optional[SapoDataSourceProperties] = Field(default=UNSET, alias="SAPOData")
    custom_connector: Optional[CustomConnectorSourceProperties] = Field(default=UNSET, alias="CustomConnector")
    pardot: Optional[PardotSourceProperties] = Field(default=UNSET, alias="Pardot")


class SourceConnectorPropertiesDict(TypedDict):
    amplitude: NotRequired[AmplitudeSourcePropertiesDict]
    datadog: NotRequired[DatadogSourcePropertiesDict]
    dynatrace: NotRequired[DynatraceSourcePropertiesDict]
    google_analytics: NotRequired[GoogleAnalyticsSourcePropertiesDict]
    infor_nexus: NotRequired[InforNexusSourcePropertiesDict]
    marketo: NotRequired[MarketoSourcePropertiesDict]
    s3: NotRequired[S3SourcePropertiesDict]
    salesforce: NotRequired[SalesforceSourcePropertiesDict]
    service_now: NotRequired[ServiceNowSourcePropertiesDict]
    singular: NotRequired[SingularSourcePropertiesDict]
    slack: NotRequired[SlackSourcePropertiesDict]
    trendmicro: NotRequired[TrendmicroSourcePropertiesDict]
    veeva: NotRequired[VeevaSourcePropertiesDict]
    zendesk: NotRequired[ZendeskSourcePropertiesDict]
    sapo_data: NotRequired[SapoDataSourcePropertiesDict]
    custom_connector: NotRequired[CustomConnectorSourcePropertiesDict]
    pardot: NotRequired[PardotSourcePropertiesDict]
