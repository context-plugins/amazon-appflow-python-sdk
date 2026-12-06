from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorTypeDescribeConnectorRequest(str, Enum):
    """The connector type, such as CUSTOMCONNECTOR, Saleforce, Marketo. Please choose CUSTOMCONNECTOR for Lambda based
    custom connectors."""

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


ConnectorTypeDescribeConnectorRequestOrStr: TypeAlias = Annotated[
    ConnectorTypeDescribeConnectorRequest | str, open_enum_validator(ConnectorTypeDescribeConnectorRequest)
]
