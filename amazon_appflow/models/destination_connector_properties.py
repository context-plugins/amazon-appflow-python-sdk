from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_connector_destination_properties import (
    CustomConnectorDestinationProperties,
    CustomConnectorDestinationPropertiesDict,
)
from .customer_profiles_destination_properties import (
    CustomerProfilesDestinationProperties,
    CustomerProfilesDestinationPropertiesDict,
)
from .event_bridge_destination_properties import EventBridgeDestinationProperties, EventBridgeDestinationPropertiesDict
from .honeycode_destination_properties import HoneycodeDestinationProperties, HoneycodeDestinationPropertiesDict
from .marketo_destination_properties import MarketoDestinationProperties, MarketoDestinationPropertiesDict
from .redshift_destination_properties import RedshiftDestinationProperties, RedshiftDestinationPropertiesDict
from .s3_destination_properties import S3DestinationProperties, S3DestinationPropertiesDict
from .salesforce_destination_properties import SalesforceDestinationProperties, SalesforceDestinationPropertiesDict
from .sapo_data_destination_properties import SapoDataDestinationProperties, SapoDataDestinationPropertiesDict
from .snowflake_destination_properties import SnowflakeDestinationProperties, SnowflakeDestinationPropertiesDict
from .upsolver_destination_properties import UpsolverDestinationProperties, UpsolverDestinationPropertiesDict
from .zendesk_destination_properties import ZendeskDestinationProperties, ZendeskDestinationPropertiesDict


class DestinationConnectorProperties(SdkBaseModel):
    redshift: Optional[RedshiftDestinationProperties] = Field(default=UNSET, alias="Redshift")
    s3: Optional[S3DestinationProperties] = Field(default=UNSET, alias="S3")
    salesforce: Optional[SalesforceDestinationProperties] = Field(default=UNSET, alias="Salesforce")
    snowflake: Optional[SnowflakeDestinationProperties] = Field(default=UNSET, alias="Snowflake")
    event_bridge: Optional[EventBridgeDestinationProperties] = Field(default=UNSET, alias="EventBridge")
    lookout_metrics: Optional[dict[str, Any]] = Field(default=UNSET, alias="LookoutMetrics")
    upsolver: Optional[UpsolverDestinationProperties] = Field(default=UNSET, alias="Upsolver")
    honeycode: Optional[HoneycodeDestinationProperties] = Field(default=UNSET, alias="Honeycode")
    customer_profiles: Optional[CustomerProfilesDestinationProperties] = Field(default=UNSET, alias="CustomerProfiles")
    zendesk: Optional[ZendeskDestinationProperties] = Field(default=UNSET, alias="Zendesk")
    marketo: Optional[MarketoDestinationProperties] = Field(default=UNSET, alias="Marketo")
    custom_connector: Optional[CustomConnectorDestinationProperties] = Field(default=UNSET, alias="CustomConnector")
    sapo_data: Optional[SapoDataDestinationProperties] = Field(default=UNSET, alias="SAPOData")


class DestinationConnectorPropertiesDict(TypedDict):
    redshift: NotRequired[RedshiftDestinationPropertiesDict]
    s3: NotRequired[S3DestinationPropertiesDict]
    salesforce: NotRequired[SalesforceDestinationPropertiesDict]
    snowflake: NotRequired[SnowflakeDestinationPropertiesDict]
    event_bridge: NotRequired[EventBridgeDestinationPropertiesDict]
    lookout_metrics: NotRequired[dict[str, Any]]
    upsolver: NotRequired[UpsolverDestinationPropertiesDict]
    honeycode: NotRequired[HoneycodeDestinationPropertiesDict]
    customer_profiles: NotRequired[CustomerProfilesDestinationPropertiesDict]
    zendesk: NotRequired[ZendeskDestinationPropertiesDict]
    marketo: NotRequired[MarketoDestinationPropertiesDict]
    custom_connector: NotRequired[CustomConnectorDestinationPropertiesDict]
    sapo_data: NotRequired[SapoDataDestinationPropertiesDict]
