from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .google_analytics_metadata import GoogleAnalyticsMetadata, GoogleAnalyticsMetadataDict
from .honeycode_metadata import HoneycodeMetadata, HoneycodeMetadataDict
from .salesforce_metadata import SalesforceMetadata, SalesforceMetadataDict
from .slack_metadata import SlackMetadata, SlackMetadataDict
from .snowflake_metadata import SnowflakeMetadata, SnowflakeMetadataDict
from .zendesk_metadata import ZendeskMetadata, ZendeskMetadataDict


class ConnectorMetadata(SdkBaseModel):
    amplitude: Optional[dict[str, Any]] = Field(default=UNSET, alias="Amplitude")
    datadog: Optional[dict[str, Any]] = Field(default=UNSET, alias="Datadog")
    dynatrace: Optional[dict[str, Any]] = Field(default=UNSET, alias="Dynatrace")
    google_analytics: Optional[GoogleAnalyticsMetadata] = Field(default=UNSET, alias="GoogleAnalytics")
    infor_nexus: Optional[dict[str, Any]] = Field(default=UNSET, alias="InforNexus")
    marketo: Optional[dict[str, Any]] = Field(default=UNSET, alias="Marketo")
    redshift: Optional[dict[str, Any]] = Field(default=UNSET, alias="Redshift")
    s3: Optional[dict[str, Any]] = Field(default=UNSET, alias="S3")
    salesforce: Optional[SalesforceMetadata] = Field(default=UNSET, alias="Salesforce")
    service_now: Optional[dict[str, Any]] = Field(default=UNSET, alias="ServiceNow")
    singular: Optional[dict[str, Any]] = Field(default=UNSET, alias="Singular")
    slack: Optional[SlackMetadata] = Field(default=UNSET, alias="Slack")
    snowflake: Optional[SnowflakeMetadata] = Field(default=UNSET, alias="Snowflake")
    trendmicro: Optional[dict[str, Any]] = Field(default=UNSET, alias="Trendmicro")
    veeva: Optional[dict[str, Any]] = Field(default=UNSET, alias="Veeva")
    zendesk: Optional[ZendeskMetadata] = Field(default=UNSET, alias="Zendesk")
    event_bridge: Optional[dict[str, Any]] = Field(default=UNSET, alias="EventBridge")
    upsolver: Optional[dict[str, Any]] = Field(default=UNSET, alias="Upsolver")
    customer_profiles: Optional[dict[str, Any]] = Field(default=UNSET, alias="CustomerProfiles")
    honeycode: Optional[HoneycodeMetadata] = Field(default=UNSET, alias="Honeycode")
    sapo_data: Optional[dict[str, Any]] = Field(default=UNSET, alias="SAPOData")
    pardot: Optional[dict[str, Any]] = Field(default=UNSET, alias="Pardot")


class ConnectorMetadataDict(TypedDict):
    amplitude: NotRequired[dict[str, Any]]
    datadog: NotRequired[dict[str, Any]]
    dynatrace: NotRequired[dict[str, Any]]
    google_analytics: NotRequired[GoogleAnalyticsMetadataDict]
    infor_nexus: NotRequired[dict[str, Any]]
    marketo: NotRequired[dict[str, Any]]
    redshift: NotRequired[dict[str, Any]]
    s3: NotRequired[dict[str, Any]]
    salesforce: NotRequired[SalesforceMetadataDict]
    service_now: NotRequired[dict[str, Any]]
    singular: NotRequired[dict[str, Any]]
    slack: NotRequired[SlackMetadataDict]
    snowflake: NotRequired[SnowflakeMetadataDict]
    trendmicro: NotRequired[dict[str, Any]]
    veeva: NotRequired[dict[str, Any]]
    zendesk: NotRequired[ZendeskMetadataDict]
    event_bridge: NotRequired[dict[str, Any]]
    upsolver: NotRequired[dict[str, Any]]
    customer_profiles: NotRequired[dict[str, Any]]
    honeycode: NotRequired[HoneycodeMetadataDict]
    sapo_data: NotRequired[dict[str, Any]]
    pardot: NotRequired[dict[str, Any]]
