from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amplitude_connector_profile_credentials import (
    AmplitudeConnectorProfileCredentials,
    AmplitudeConnectorProfileCredentialsDict,
)
from .custom_connector_profile_credentials import (
    CustomConnectorProfileCredentials,
    CustomConnectorProfileCredentialsDict,
)
from .datadog_connector_profile_credentials import (
    DatadogConnectorProfileCredentials,
    DatadogConnectorProfileCredentialsDict,
)
from .dynatrace_connector_profile_credentials import (
    DynatraceConnectorProfileCredentials,
    DynatraceConnectorProfileCredentialsDict,
)
from .google_analytics_connector_profile_credentials import (
    GoogleAnalyticsConnectorProfileCredentials,
    GoogleAnalyticsConnectorProfileCredentialsDict,
)
from .honeycode_connector_profile_credentials import (
    HoneycodeConnectorProfileCredentials,
    HoneycodeConnectorProfileCredentialsDict,
)
from .infor_nexus_connector_profile_credentials import (
    InforNexusConnectorProfileCredentials,
    InforNexusConnectorProfileCredentialsDict,
)
from .marketo_connector_profile_credentials import (
    MarketoConnectorProfileCredentials,
    MarketoConnectorProfileCredentialsDict,
)
from .pardot_connector_profile_credentials import (
    PardotConnectorProfileCredentials,
    PardotConnectorProfileCredentialsDict,
)
from .redshift_connector_profile_credentials import (
    RedshiftConnectorProfileCredentials,
    RedshiftConnectorProfileCredentialsDict,
)
from .salesforce_connector_profile_credentials import (
    SalesforceConnectorProfileCredentials,
    SalesforceConnectorProfileCredentialsDict,
)
from .sapo_data_connector_profile_credentials import (
    SapoDataConnectorProfileCredentials,
    SapoDataConnectorProfileCredentialsDict,
)
from .service_now_connector_profile_credentials import (
    ServiceNowConnectorProfileCredentials,
    ServiceNowConnectorProfileCredentialsDict,
)
from .singular_connector_profile_credentials import (
    SingularConnectorProfileCredentials,
    SingularConnectorProfileCredentialsDict,
)
from .slack_connector_profile_credentials import SlackConnectorProfileCredentials, SlackConnectorProfileCredentialsDict
from .snowflake_connector_profile_credentials import (
    SnowflakeConnectorProfileCredentials,
    SnowflakeConnectorProfileCredentialsDict,
)
from .trendmicro_connector_profile_credentials import (
    TrendmicroConnectorProfileCredentials,
    TrendmicroConnectorProfileCredentialsDict,
)
from .veeva_connector_profile_credentials import VeevaConnectorProfileCredentials, VeevaConnectorProfileCredentialsDict
from .zendesk_connector_profile_credentials import (
    ZendeskConnectorProfileCredentials,
    ZendeskConnectorProfileCredentialsDict,
)


class ConnectorProfileCredentials(SdkBaseModel):
    amplitude: Optional[AmplitudeConnectorProfileCredentials] = Field(default=UNSET, alias="Amplitude")
    datadog: Optional[DatadogConnectorProfileCredentials] = Field(default=UNSET, alias="Datadog")
    dynatrace: Optional[DynatraceConnectorProfileCredentials] = Field(default=UNSET, alias="Dynatrace")
    google_analytics: Optional[GoogleAnalyticsConnectorProfileCredentials] = Field(
        default=UNSET, alias="GoogleAnalytics"
    )
    honeycode: Optional[HoneycodeConnectorProfileCredentials] = Field(default=UNSET, alias="Honeycode")
    infor_nexus: Optional[InforNexusConnectorProfileCredentials] = Field(default=UNSET, alias="InforNexus")
    marketo: Optional[MarketoConnectorProfileCredentials] = Field(default=UNSET, alias="Marketo")
    redshift: Optional[RedshiftConnectorProfileCredentials] = Field(default=UNSET, alias="Redshift")
    salesforce: Optional[SalesforceConnectorProfileCredentials] = Field(default=UNSET, alias="Salesforce")
    service_now: Optional[ServiceNowConnectorProfileCredentials] = Field(default=UNSET, alias="ServiceNow")
    singular: Optional[SingularConnectorProfileCredentials] = Field(default=UNSET, alias="Singular")
    slack: Optional[SlackConnectorProfileCredentials] = Field(default=UNSET, alias="Slack")
    snowflake: Optional[SnowflakeConnectorProfileCredentials] = Field(default=UNSET, alias="Snowflake")
    trendmicro: Optional[TrendmicroConnectorProfileCredentials] = Field(default=UNSET, alias="Trendmicro")
    veeva: Optional[VeevaConnectorProfileCredentials] = Field(default=UNSET, alias="Veeva")
    zendesk: Optional[ZendeskConnectorProfileCredentials] = Field(default=UNSET, alias="Zendesk")
    sapo_data: Optional[SapoDataConnectorProfileCredentials] = Field(default=UNSET, alias="SAPOData")
    custom_connector: Optional[CustomConnectorProfileCredentials] = Field(default=UNSET, alias="CustomConnector")
    pardot: Optional[PardotConnectorProfileCredentials] = Field(default=UNSET, alias="Pardot")


class ConnectorProfileCredentialsDict(TypedDict):
    amplitude: NotRequired[AmplitudeConnectorProfileCredentialsDict]
    datadog: NotRequired[DatadogConnectorProfileCredentialsDict]
    dynatrace: NotRequired[DynatraceConnectorProfileCredentialsDict]
    google_analytics: NotRequired[GoogleAnalyticsConnectorProfileCredentialsDict]
    honeycode: NotRequired[HoneycodeConnectorProfileCredentialsDict]
    infor_nexus: NotRequired[InforNexusConnectorProfileCredentialsDict]
    marketo: NotRequired[MarketoConnectorProfileCredentialsDict]
    redshift: NotRequired[RedshiftConnectorProfileCredentialsDict]
    salesforce: NotRequired[SalesforceConnectorProfileCredentialsDict]
    service_now: NotRequired[ServiceNowConnectorProfileCredentialsDict]
    singular: NotRequired[SingularConnectorProfileCredentialsDict]
    slack: NotRequired[SlackConnectorProfileCredentialsDict]
    snowflake: NotRequired[SnowflakeConnectorProfileCredentialsDict]
    trendmicro: NotRequired[TrendmicroConnectorProfileCredentialsDict]
    veeva: NotRequired[VeevaConnectorProfileCredentialsDict]
    zendesk: NotRequired[ZendeskConnectorProfileCredentialsDict]
    sapo_data: NotRequired[SapoDataConnectorProfileCredentialsDict]
    custom_connector: NotRequired[CustomConnectorProfileCredentialsDict]
    pardot: NotRequired[PardotConnectorProfileCredentialsDict]
