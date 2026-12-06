from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorTypeResetConnectorMetadataCacheRequest(str, Enum):
    """The type of connector to reset cached metadata for. You must include this parameter in your request if you're
    resetting the cache for any of the following connectors: Connect Customer, Amazon EventBridge, Amazon Lookout for
    Metrics, Amazon S3, or Upsolver. If you're resetting the cache for any other connector, you can omit this parameter
    from your request."""

    SALESFORCE = "Salesforce"
    SINGULAR = "Singular"
    SLACK = "Slack"
    REDSHIFT = "Redshift"
    S3 = "S3"
    MARKETO = "Marketo"
    GOOGLEANALYTICS = "Googleanalytics"
    ZENDESK = "Zendesk"
    SERVICENOW = "Servicenow"
    DATADOG = "Datadog"
    TRENDMICRO = "Trendmicro"
    SNOWFLAKE = "Snowflake"
    DYNATRACE = "Dynatrace"
    INFORNEXUS = "Infornexus"
    AMPLITUDE = "Amplitude"
    VEEVA = "Veeva"
    EVENT_BRIDGE = "EventBridge"
    LOOKOUT_METRICS = "LookoutMetrics"
    UPSOLVER = "Upsolver"
    HONEYCODE = "Honeycode"
    CUSTOMER_PROFILES = "CustomerProfiles"
    SAPO_DATA = "SAPOData"
    CUSTOM_CONNECTOR = "CustomConnector"
    PARDOT = "Pardot"

    __str__ = str.__str__


ConnectorTypeResetConnectorMetadataCacheRequestOrStr: TypeAlias = Annotated[
    ConnectorTypeResetConnectorMetadataCacheRequest | str,
    open_enum_validator(ConnectorTypeResetConnectorMetadataCacheRequest),
]
