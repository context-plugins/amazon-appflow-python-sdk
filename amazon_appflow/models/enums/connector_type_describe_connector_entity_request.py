from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorTypeDescribeConnectorEntityRequest(str, Enum):
    """The type of connector application, such as Salesforce, Amplitude, and so on."""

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


ConnectorTypeDescribeConnectorEntityRequestOrStr: TypeAlias = Annotated[
    ConnectorTypeDescribeConnectorEntityRequest | str, open_enum_validator(ConnectorTypeDescribeConnectorEntityRequest)
]
