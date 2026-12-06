from .aggregation_type import AggregationType, AggregationTypeOrStr
from .amplitude import Amplitude, AmplitudeOrStr
from .authentication_type import AuthenticationType, AuthenticationTypeOrStr
from .catalog_type import CatalogType, CatalogTypeOrStr
from .connection_mode import ConnectionMode, ConnectionModeOrStr
from .connection_mode_create_connector_profile_request import (
    ConnectionModeCreateConnectorProfileRequest,
    ConnectionModeCreateConnectorProfileRequestOrStr,
)
from .connector_provisioning_type import ConnectorProvisioningType, ConnectorProvisioningTypeOrStr
from .connector_provisioning_type_connector_detail import (
    ConnectorProvisioningTypeConnectorDetail,
    ConnectorProvisioningTypeConnectorDetailOrStr,
)
from .connector_provisioning_type_register_connector_request import (
    ConnectorProvisioningTypeRegisterConnectorRequest,
    ConnectorProvisioningTypeRegisterConnectorRequestOrStr,
)
from .connector_type import ConnectorType, ConnectorTypeOrStr
from .connector_type_describe_connector_entity_request import (
    ConnectorTypeDescribeConnectorEntityRequest,
    ConnectorTypeDescribeConnectorEntityRequestOrStr,
)
from .connector_type_describe_connector_request import (
    ConnectorTypeDescribeConnectorRequest,
    ConnectorTypeDescribeConnectorRequestOrStr,
)
from .connector_type_describe_connectors_request import (
    ConnectorTypeDescribeConnectorsRequest,
    ConnectorTypeDescribeConnectorsRequestOrStr,
)
from .connector_type_reset_connector_metadata_cache_request import (
    ConnectorTypeResetConnectorMetadataCacheRequest,
    ConnectorTypeResetConnectorMetadataCacheRequestOrStr,
)
from .connector_type_variant_cpezpl import ConnectorTypeVariantCpezpl, ConnectorTypeVariantCpezplOrStr
from .custom_connector import CustomConnector, CustomConnectorOrStr
from .data_pull_mode import DataPullMode, DataPullModeOrStr
from .data_transfer_api_salesforce_destination_properties import (
    DataTransferApiSalesforceDestinationProperties,
    DataTransferApiSalesforceDestinationPropertiesOrStr,
)
from .data_transfer_api_salesforce_metadata import (
    DataTransferApiSalesforceMetadata,
    DataTransferApiSalesforceMetadataOrStr,
)
from .data_transfer_api_salesforce_source_properties import (
    DataTransferApiSalesforceSourceProperties,
    DataTransferApiSalesforceSourcePropertiesOrStr,
)
from .datadog import Datadog, DatadogOrStr
from .destination_connector_type import DestinationConnectorType, DestinationConnectorTypeOrStr
from .dynatrace import Dynatrace, DynatraceOrStr
from .execution_status import ExecutionStatus, ExecutionStatusOrStr
from .failure_cause import FailureCause, FailureCauseOrStr
from .file_type import FileType, FileTypeOrStr
from .file_type_upsolver_s3_output_format_config import (
    FileTypeUpsolverS3OutputFormatConfig,
    FileTypeUpsolverS3OutputFormatConfigOrStr,
)
from .filter_operator import FilterOperator, FilterOperatorOrStr
from .flow_status import FlowStatus, FlowStatusOrStr
from .google_analytics import GoogleAnalytics, GoogleAnalyticsOrStr
from .infor_nexus import InforNexus, InforNexusOrStr
from .marketo import Marketo, MarketoOrStr
from .most_recent_execution_status import MostRecentExecutionStatus, MostRecentExecutionStatusOrStr
from .o_auth2_grant_type import OAuth2GrantType, OAuth2GrantTypeOrStr
from .o_auth2_grant_type_salesforce_connector_profile_credentials import (
    OAuth2GrantTypeSalesforceConnectorProfileCredentials,
    OAuth2GrantTypeSalesforceConnectorProfileCredentialsOrStr,
)
from .oauth2_grant_types_supported import Oauth2GrantTypesSupported, Oauth2GrantTypesSupportedOrStr
from .pardot import Pardot, PardotOrStr
from .path_prefix_hierarchy import PathPrefixHierarchy, PathPrefixHierarchyOrStr
from .prefix_format import PrefixFormat, PrefixFormatOrStr
from .prefix_type import PrefixType, PrefixTypeOrStr
from .s3 import S3, S3OrStr
from .s3_input_file_type import S3InputFileType, S3InputFileTypeOrStr
from .salesforce import Salesforce, SalesforceOrStr
from .sapo_data import SapoData, SapoDataOrStr
from .service_now import ServiceNow, ServiceNowOrStr
from .singular import Singular, SingularOrStr
from .slack import Slack, SlackOrStr
from .source_connector_type import SourceConnectorType, SourceConnectorTypeOrStr
from .status import Status, StatusOrStr
from .status_amazon_appflow_flows_api import StatusAmazonAppflowFlowsApi, StatusAmazonAppflowFlowsApiOrStr
from .supported_data_transfer_type import SupportedDataTransferType, SupportedDataTransferTypeOrStr
from .supported_destination_connector import SupportedDestinationConnector, SupportedDestinationConnectorOrStr
from .supported_operator import SupportedOperator, SupportedOperatorOrStr
from .supported_scheduling_frequency import SupportedSchedulingFrequency, SupportedSchedulingFrequencyOrStr
from .supported_trigger_type import SupportedTriggerType, SupportedTriggerTypeOrStr
from .supported_write_operation import SupportedWriteOperation, SupportedWriteOperationOrStr
from .task_type import TaskType, TaskTypeOrStr
from .trendmicro import Trendmicro, TrendmicroOrStr
from .trigger_type import TriggerType, TriggerTypeOrStr
from .type import Type, TypeOrStr
from .type_data_transfer_api import TypeDataTransferApi, TypeDataTransferApiOrStr
from .veeva import Veeva, VeevaOrStr
from .write_operation_type import WriteOperationType, WriteOperationTypeOrStr
from .write_operation_type_salesforce_destination_properties import (
    WriteOperationTypeSalesforceDestinationProperties,
    WriteOperationTypeSalesforceDestinationPropertiesOrStr,
)
from .write_operation_type_variant_dwroqw import WriteOperationTypeVariantDwroqw, WriteOperationTypeVariantDwroqwOrStr
from .zendesk import Zendesk, ZendeskOrStr

__all__ = [
    "AggregationType",
    "AggregationTypeOrStr",
    "Amplitude",
    "AmplitudeOrStr",
    "AuthenticationType",
    "AuthenticationTypeOrStr",
    "CatalogType",
    "CatalogTypeOrStr",
    "ConnectionMode",
    "ConnectionModeCreateConnectorProfileRequest",
    "ConnectionModeCreateConnectorProfileRequestOrStr",
    "ConnectionModeOrStr",
    "ConnectorProvisioningType",
    "ConnectorProvisioningTypeConnectorDetail",
    "ConnectorProvisioningTypeConnectorDetailOrStr",
    "ConnectorProvisioningTypeOrStr",
    "ConnectorProvisioningTypeRegisterConnectorRequest",
    "ConnectorProvisioningTypeRegisterConnectorRequestOrStr",
    "ConnectorType",
    "ConnectorTypeDescribeConnectorEntityRequest",
    "ConnectorTypeDescribeConnectorEntityRequestOrStr",
    "ConnectorTypeDescribeConnectorRequest",
    "ConnectorTypeDescribeConnectorRequestOrStr",
    "ConnectorTypeDescribeConnectorsRequest",
    "ConnectorTypeDescribeConnectorsRequestOrStr",
    "ConnectorTypeOrStr",
    "ConnectorTypeResetConnectorMetadataCacheRequest",
    "ConnectorTypeResetConnectorMetadataCacheRequestOrStr",
    "ConnectorTypeVariantCpezpl",
    "ConnectorTypeVariantCpezplOrStr",
    "CustomConnector",
    "CustomConnectorOrStr",
    "DataPullMode",
    "DataPullModeOrStr",
    "DataTransferApiSalesforceDestinationProperties",
    "DataTransferApiSalesforceDestinationPropertiesOrStr",
    "DataTransferApiSalesforceMetadata",
    "DataTransferApiSalesforceMetadataOrStr",
    "DataTransferApiSalesforceSourceProperties",
    "DataTransferApiSalesforceSourcePropertiesOrStr",
    "Datadog",
    "DatadogOrStr",
    "DestinationConnectorType",
    "DestinationConnectorTypeOrStr",
    "Dynatrace",
    "DynatraceOrStr",
    "ExecutionStatus",
    "ExecutionStatusOrStr",
    "FailureCause",
    "FailureCauseOrStr",
    "FileType",
    "FileTypeOrStr",
    "FileTypeUpsolverS3OutputFormatConfig",
    "FileTypeUpsolverS3OutputFormatConfigOrStr",
    "FilterOperator",
    "FilterOperatorOrStr",
    "FlowStatus",
    "FlowStatusOrStr",
    "GoogleAnalytics",
    "GoogleAnalyticsOrStr",
    "InforNexus",
    "InforNexusOrStr",
    "Marketo",
    "MarketoOrStr",
    "MostRecentExecutionStatus",
    "MostRecentExecutionStatusOrStr",
    "OAuth2GrantType",
    "OAuth2GrantTypeOrStr",
    "OAuth2GrantTypeSalesforceConnectorProfileCredentials",
    "OAuth2GrantTypeSalesforceConnectorProfileCredentialsOrStr",
    "Oauth2GrantTypesSupported",
    "Oauth2GrantTypesSupportedOrStr",
    "Pardot",
    "PardotOrStr",
    "PathPrefixHierarchy",
    "PathPrefixHierarchyOrStr",
    "PrefixFormat",
    "PrefixFormatOrStr",
    "PrefixType",
    "PrefixTypeOrStr",
    "S3",
    "S3InputFileType",
    "S3InputFileTypeOrStr",
    "S3OrStr",
    "Salesforce",
    "SalesforceOrStr",
    "SapoData",
    "SapoDataOrStr",
    "ServiceNow",
    "ServiceNowOrStr",
    "Singular",
    "SingularOrStr",
    "Slack",
    "SlackOrStr",
    "SourceConnectorType",
    "SourceConnectorTypeOrStr",
    "Status",
    "StatusAmazonAppflowFlowsApi",
    "StatusAmazonAppflowFlowsApiOrStr",
    "StatusOrStr",
    "SupportedDataTransferType",
    "SupportedDataTransferTypeOrStr",
    "SupportedDestinationConnector",
    "SupportedDestinationConnectorOrStr",
    "SupportedOperator",
    "SupportedOperatorOrStr",
    "SupportedSchedulingFrequency",
    "SupportedSchedulingFrequencyOrStr",
    "SupportedTriggerType",
    "SupportedTriggerTypeOrStr",
    "SupportedWriteOperation",
    "SupportedWriteOperationOrStr",
    "TaskType",
    "TaskTypeOrStr",
    "Trendmicro",
    "TrendmicroOrStr",
    "TriggerType",
    "TriggerTypeOrStr",
    "Type",
    "TypeDataTransferApi",
    "TypeDataTransferApiOrStr",
    "TypeOrStr",
    "Veeva",
    "VeevaOrStr",
    "WriteOperationType",
    "WriteOperationTypeOrStr",
    "WriteOperationTypeSalesforceDestinationProperties",
    "WriteOperationTypeSalesforceDestinationPropertiesOrStr",
    "WriteOperationTypeVariantDwroqw",
    "WriteOperationTypeVariantDwroqwOrStr",
    "Zendesk",
    "ZendeskOrStr",
]
