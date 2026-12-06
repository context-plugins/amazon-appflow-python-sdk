from . import enums
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .aggregation_config import AggregationConfig, AggregationConfigDict
from .amplitude_connector_profile_credentials import (
    AmplitudeConnectorProfileCredentials,
    AmplitudeConnectorProfileCredentialsDict,
)
from .amplitude_source_properties import AmplitudeSourceProperties, AmplitudeSourcePropertiesDict
from .api_key_credentials import ApiKeyCredentials, ApiKeyCredentialsDict
from .auth_parameter import AuthParameter, AuthParameterDict
from .authentication_config import AuthenticationConfig, AuthenticationConfigDict
from .basic_auth_credentials_model import BasicAuthCredentialsModel, BasicAuthCredentialsModelDict
from .cancel_flow_executions_request import CancelFlowExecutionsRequest, CancelFlowExecutionsRequestDict
from .cancel_flow_executions_response import CancelFlowExecutionsResponse, CancelFlowExecutionsResponseDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .connector_authentication_exception import ConnectorAuthenticationException, ConnectorAuthenticationExceptionDict
from .connector_authentication_exception_error import (
    ConnectorAuthenticationExceptionError,
    ConnectorAuthenticationExceptionErrorDict,
)
from .connector_configuration import ConnectorConfiguration, ConnectorConfigurationDict
from .connector_detail import ConnectorDetail, ConnectorDetailDict
from .connector_entity import ConnectorEntity, ConnectorEntityDict
from .connector_entity_field import ConnectorEntityField, ConnectorEntityFieldDict
from .connector_metadata import ConnectorMetadata, ConnectorMetadataDict
from .connector_o_auth_request import ConnectorOAuthRequest, ConnectorOAuthRequestDict
from .connector_operator import ConnectorOperator, ConnectorOperatorDict
from .connector_profile import ConnectorProfile, ConnectorProfileDict
from .connector_profile_config import ConnectorProfileConfig, ConnectorProfileConfigDict
from .connector_profile_credentials import ConnectorProfileCredentials, ConnectorProfileCredentialsDict
from .connector_profile_properties import ConnectorProfileProperties, ConnectorProfilePropertiesDict
from .connector_provisioning_config import ConnectorProvisioningConfig, ConnectorProvisioningConfigDict
from .connector_runtime_setting import ConnectorRuntimeSetting, ConnectorRuntimeSettingDict
from .connector_server_exception import ConnectorServerException, ConnectorServerExceptionDict
from .connector_server_exception_error import ConnectorServerExceptionError, ConnectorServerExceptionErrorDict
from .create_connector_profile_request import CreateConnectorProfileRequest, CreateConnectorProfileRequestDict
from .create_connector_profile_response import CreateConnectorProfileResponse, CreateConnectorProfileResponseDict
from .create_flow_request import CreateFlowRequest, CreateFlowRequestDict
from .create_flow_response import CreateFlowResponse, CreateFlowResponseDict
from .custom_auth_config import CustomAuthConfig, CustomAuthConfigDict
from .custom_auth_credentials import CustomAuthCredentials, CustomAuthCredentialsDict
from .custom_connector_destination_properties import (
    CustomConnectorDestinationProperties,
    CustomConnectorDestinationPropertiesDict,
)
from .custom_connector_profile_credentials import (
    CustomConnectorProfileCredentials,
    CustomConnectorProfileCredentialsDict,
)
from .custom_connector_profile_properties import CustomConnectorProfileProperties, CustomConnectorProfilePropertiesDict
from .custom_connector_source_properties import CustomConnectorSourceProperties, CustomConnectorSourcePropertiesDict
from .customer_profiles_destination_properties import (
    CustomerProfilesDestinationProperties,
    CustomerProfilesDestinationPropertiesDict,
)
from .data_transfer_api import DataTransferApi, DataTransferApiDict
from .datadog_connector_profile_credentials import (
    DatadogConnectorProfileCredentials,
    DatadogConnectorProfileCredentialsDict,
)
from .datadog_connector_profile_properties import (
    DatadogConnectorProfileProperties,
    DatadogConnectorProfilePropertiesDict,
)
from .datadog_source_properties import DatadogSourceProperties, DatadogSourcePropertiesDict
from .delete_connector_profile_request import DeleteConnectorProfileRequest, DeleteConnectorProfileRequestDict
from .delete_flow_request import DeleteFlowRequest, DeleteFlowRequestDict
from .describe_connector_entity_request import DescribeConnectorEntityRequest, DescribeConnectorEntityRequestDict
from .describe_connector_entity_response import DescribeConnectorEntityResponse, DescribeConnectorEntityResponseDict
from .describe_connector_profiles_request import DescribeConnectorProfilesRequest, DescribeConnectorProfilesRequestDict
from .describe_connector_profiles_response import (
    DescribeConnectorProfilesResponse,
    DescribeConnectorProfilesResponseDict,
)
from .describe_connector_request import DescribeConnectorRequest, DescribeConnectorRequestDict
from .describe_connector_response import DescribeConnectorResponse, DescribeConnectorResponseDict
from .describe_connectors_request import DescribeConnectorsRequest, DescribeConnectorsRequestDict
from .describe_connectors_response import DescribeConnectorsResponse, DescribeConnectorsResponseDict
from .describe_flow_execution_records_request import (
    DescribeFlowExecutionRecordsRequest,
    DescribeFlowExecutionRecordsRequestDict,
)
from .describe_flow_execution_records_response import (
    DescribeFlowExecutionRecordsResponse,
    DescribeFlowExecutionRecordsResponseDict,
)
from .describe_flow_request import DescribeFlowRequest, DescribeFlowRequestDict
from .describe_flow_response import DescribeFlowResponse, DescribeFlowResponseDict
from .destination_connector_properties import DestinationConnectorProperties, DestinationConnectorPropertiesDict
from .destination_field_properties import DestinationFieldProperties, DestinationFieldPropertiesDict
from .destination_flow_config import DestinationFlowConfig, DestinationFlowConfigDict
from .dynatrace_connector_profile_credentials import (
    DynatraceConnectorProfileCredentials,
    DynatraceConnectorProfileCredentialsDict,
)
from .dynatrace_connector_profile_properties import (
    DynatraceConnectorProfileProperties,
    DynatraceConnectorProfilePropertiesDict,
)
from .dynatrace_source_properties import DynatraceSourceProperties, DynatraceSourcePropertiesDict
from .error_handling_config import ErrorHandlingConfig, ErrorHandlingConfigDict
from .error_info import ErrorInfo, ErrorInfoDict
from .event_bridge_destination_properties import EventBridgeDestinationProperties, EventBridgeDestinationPropertiesDict
from .execution_details import ExecutionDetails, ExecutionDetailsDict
from .execution_record import ExecutionRecord, ExecutionRecordDict
from .execution_result import ExecutionResult, ExecutionResultDict
from .field_type_details import FieldTypeDetails, FieldTypeDetailsDict
from .flow_definition import FlowDefinition, FlowDefinitionDict
from .glue_data_catalog_config import GlueDataCatalogConfig, GlueDataCatalogConfigDict
from .google_analytics_connector_profile_credentials import (
    GoogleAnalyticsConnectorProfileCredentials,
    GoogleAnalyticsConnectorProfileCredentialsDict,
)
from .google_analytics_metadata import GoogleAnalyticsMetadata, GoogleAnalyticsMetadataDict
from .google_analytics_source_properties import GoogleAnalyticsSourceProperties, GoogleAnalyticsSourcePropertiesDict
from .honeycode_connector_profile_credentials import (
    HoneycodeConnectorProfileCredentials,
    HoneycodeConnectorProfileCredentialsDict,
)
from .honeycode_destination_properties import HoneycodeDestinationProperties, HoneycodeDestinationPropertiesDict
from .honeycode_metadata import HoneycodeMetadata, HoneycodeMetadataDict
from .incremental_pull_config import IncrementalPullConfig, IncrementalPullConfigDict
from .infor_nexus_connector_profile_credentials import (
    InforNexusConnectorProfileCredentials,
    InforNexusConnectorProfileCredentialsDict,
)
from .infor_nexus_connector_profile_properties import (
    InforNexusConnectorProfileProperties,
    InforNexusConnectorProfilePropertiesDict,
)
from .infor_nexus_source_properties import InforNexusSourceProperties, InforNexusSourcePropertiesDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .lambda_connector_provisioning_config import (
    LambdaConnectorProvisioningConfig,
    LambdaConnectorProvisioningConfigDict,
)
from .list_connector_entities_request import ListConnectorEntitiesRequest, ListConnectorEntitiesRequestDict
from .list_connector_entities_response import ListConnectorEntitiesResponse, ListConnectorEntitiesResponseDict
from .list_connectors_request import ListConnectorsRequest, ListConnectorsRequestDict
from .list_connectors_response import ListConnectorsResponse, ListConnectorsResponseDict
from .list_flows_request import ListFlowsRequest, ListFlowsRequestDict
from .list_flows_response import ListFlowsResponse, ListFlowsResponseDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .marketo_connector_profile_credentials import (
    MarketoConnectorProfileCredentials,
    MarketoConnectorProfileCredentialsDict,
)
from .marketo_connector_profile_properties import (
    MarketoConnectorProfileProperties,
    MarketoConnectorProfilePropertiesDict,
)
from .marketo_destination_properties import MarketoDestinationProperties, MarketoDestinationPropertiesDict
from .marketo_source_properties import MarketoSourceProperties, MarketoSourcePropertiesDict
from .metadata_catalog_config import MetadataCatalogConfig, MetadataCatalogConfigDict
from .metadata_catalog_detail import MetadataCatalogDetail, MetadataCatalogDetailDict
from .o_auth2_credentials_model import OAuth2CredentialsModel, OAuth2CredentialsModelDict
from .o_auth2_custom_parameter import OAuth2CustomParameter, OAuth2CustomParameterDict
from .o_auth2_defaults import OAuth2Defaults, OAuth2DefaultsDict
from .o_auth2_properties import OAuth2Properties, OAuth2PropertiesDict
from .o_auth_credentials import OAuthCredentials, OAuthCredentialsDict
from .o_auth_properties import OAuthProperties, OAuthPropertiesDict
from .pardot_connector_profile_credentials import (
    PardotConnectorProfileCredentials,
    PardotConnectorProfileCredentialsDict,
)
from .pardot_connector_profile_properties import PardotConnectorProfileProperties, PardotConnectorProfilePropertiesDict
from .pardot_source_properties import PardotSourceProperties, PardotSourcePropertiesDict
from .prefix_config import PrefixConfig, PrefixConfigDict
from .private_connection_provisioning_state import (
    PrivateConnectionProvisioningState,
    PrivateConnectionProvisioningStateDict,
)
from .range import Range, RangeDict
from .redshift_connector_profile_credentials import (
    RedshiftConnectorProfileCredentials,
    RedshiftConnectorProfileCredentialsDict,
)
from .redshift_connector_profile_properties import (
    RedshiftConnectorProfileProperties,
    RedshiftConnectorProfilePropertiesDict,
)
from .redshift_destination_properties import RedshiftDestinationProperties, RedshiftDestinationPropertiesDict
from .register_connector_request import RegisterConnectorRequest, RegisterConnectorRequestDict
from .register_connector_response import RegisterConnectorResponse, RegisterConnectorResponseDict
from .registration_output import RegistrationOutput, RegistrationOutputDict
from .reset_connector_metadata_cache_request import (
    ResetConnectorMetadataCacheRequest,
    ResetConnectorMetadataCacheRequestDict,
)
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .s3_destination_properties import S3DestinationProperties, S3DestinationPropertiesDict
from .s3_input_format_config import S3InputFormatConfig, S3InputFormatConfigDict
from .s3_output_format_config import S3OutputFormatConfig, S3OutputFormatConfigDict
from .s3_source_properties import S3SourceProperties, S3SourcePropertiesDict
from .salesforce_connector_profile_credentials import (
    SalesforceConnectorProfileCredentials,
    SalesforceConnectorProfileCredentialsDict,
)
from .salesforce_connector_profile_properties import (
    SalesforceConnectorProfileProperties,
    SalesforceConnectorProfilePropertiesDict,
)
from .salesforce_destination_properties import SalesforceDestinationProperties, SalesforceDestinationPropertiesDict
from .salesforce_metadata import SalesforceMetadata, SalesforceMetadataDict
from .salesforce_source_properties import SalesforceSourceProperties, SalesforceSourcePropertiesDict
from .sapo_data_connector_profile_credentials import (
    SapoDataConnectorProfileCredentials,
    SapoDataConnectorProfileCredentialsDict,
)
from .sapo_data_connector_profile_properties import (
    SapoDataConnectorProfileProperties,
    SapoDataConnectorProfilePropertiesDict,
)
from .sapo_data_destination_properties import SapoDataDestinationProperties, SapoDataDestinationPropertiesDict
from .sapo_data_pagination_config import SapoDataPaginationConfig, SapoDataPaginationConfigDict
from .sapo_data_parallelism_config import SapoDataParallelismConfig, SapoDataParallelismConfigDict
from .sapo_data_source_properties import SapoDataSourceProperties, SapoDataSourcePropertiesDict
from .scheduled_trigger_properties import ScheduledTriggerProperties, ScheduledTriggerPropertiesDict
from .service_now_connector_profile_credentials import (
    ServiceNowConnectorProfileCredentials,
    ServiceNowConnectorProfileCredentialsDict,
)
from .service_now_connector_profile_properties import (
    ServiceNowConnectorProfileProperties,
    ServiceNowConnectorProfilePropertiesDict,
)
from .service_now_source_properties import ServiceNowSourceProperties, ServiceNowSourcePropertiesDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .singular_connector_profile_credentials import (
    SingularConnectorProfileCredentials,
    SingularConnectorProfileCredentialsDict,
)
from .singular_source_properties import SingularSourceProperties, SingularSourcePropertiesDict
from .slack_connector_profile_credentials import SlackConnectorProfileCredentials, SlackConnectorProfileCredentialsDict
from .slack_connector_profile_properties import SlackConnectorProfileProperties, SlackConnectorProfilePropertiesDict
from .slack_metadata import SlackMetadata, SlackMetadataDict
from .slack_source_properties import SlackSourceProperties, SlackSourcePropertiesDict
from .snowflake_connector_profile_credentials import (
    SnowflakeConnectorProfileCredentials,
    SnowflakeConnectorProfileCredentialsDict,
)
from .snowflake_connector_profile_properties import (
    SnowflakeConnectorProfileProperties,
    SnowflakeConnectorProfilePropertiesDict,
)
from .snowflake_destination_properties import SnowflakeDestinationProperties, SnowflakeDestinationPropertiesDict
from .snowflake_metadata import SnowflakeMetadata, SnowflakeMetadataDict
from .source_connector_properties import SourceConnectorProperties, SourceConnectorPropertiesDict
from .source_field_properties import SourceFieldProperties, SourceFieldPropertiesDict
from .source_flow_config import SourceFlowConfig, SourceFlowConfigDict
from .start_flow_request import StartFlowRequest, StartFlowRequestDict
from .start_flow_response import StartFlowResponse, StartFlowResponseDict
from .stop_flow_request import StopFlowRequest, StopFlowRequestDict
from .stop_flow_response import StopFlowResponse, StopFlowResponseDict
from .success_response_handling_config import SuccessResponseHandlingConfig, SuccessResponseHandlingConfigDict
from .supported_field_type_details import SupportedFieldTypeDetails, SupportedFieldTypeDetailsDict
from .tags_request import TagsRequest, TagsRequestDict
from .task import Task, TaskDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .trendmicro_connector_profile_credentials import (
    TrendmicroConnectorProfileCredentials,
    TrendmicroConnectorProfileCredentialsDict,
)
from .trendmicro_source_properties import TrendmicroSourceProperties, TrendmicroSourcePropertiesDict
from .trigger_config import TriggerConfig, TriggerConfigDict
from .trigger_properties import TriggerProperties, TriggerPropertiesDict
from .unregister_connector_request import UnregisterConnectorRequest, UnregisterConnectorRequestDict
from .unsupported_operation_exception import UnsupportedOperationException, UnsupportedOperationExceptionDict
from .unsupported_operation_exception_error import (
    UnsupportedOperationExceptionError,
    UnsupportedOperationExceptionErrorDict,
)
from .update_connector_profile_request import UpdateConnectorProfileRequest, UpdateConnectorProfileRequestDict
from .update_connector_profile_response import UpdateConnectorProfileResponse, UpdateConnectorProfileResponseDict
from .update_connector_registration_request import (
    UpdateConnectorRegistrationRequest,
    UpdateConnectorRegistrationRequestDict,
)
from .update_connector_registration_response import (
    UpdateConnectorRegistrationResponse,
    UpdateConnectorRegistrationResponseDict,
)
from .update_flow_request import UpdateFlowRequest, UpdateFlowRequestDict
from .update_flow_response import UpdateFlowResponse, UpdateFlowResponseDict
from .upsolver_destination_properties import UpsolverDestinationProperties, UpsolverDestinationPropertiesDict
from .upsolver_s3_output_format_config import UpsolverS3OutputFormatConfig, UpsolverS3OutputFormatConfigDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .veeva_connector_profile_credentials import VeevaConnectorProfileCredentials, VeevaConnectorProfileCredentialsDict
from .veeva_connector_profile_properties import VeevaConnectorProfileProperties, VeevaConnectorProfilePropertiesDict
from .veeva_source_properties import VeevaSourceProperties, VeevaSourcePropertiesDict
from .zendesk_connector_profile_credentials import (
    ZendeskConnectorProfileCredentials,
    ZendeskConnectorProfileCredentialsDict,
)
from .zendesk_connector_profile_properties import (
    ZendeskConnectorProfileProperties,
    ZendeskConnectorProfilePropertiesDict,
)
from .zendesk_destination_properties import ZendeskDestinationProperties, ZendeskDestinationPropertiesDict
from .zendesk_metadata import ZendeskMetadata, ZendeskMetadataDict
from .zendesk_source_properties import ZendeskSourceProperties, ZendeskSourcePropertiesDict

__all__ = [
    "enums",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AggregationConfig",
    "AggregationConfigDict",
    "AmplitudeConnectorProfileCredentials",
    "AmplitudeConnectorProfileCredentialsDict",
    "AmplitudeSourceProperties",
    "AmplitudeSourcePropertiesDict",
    "ApiKeyCredentials",
    "ApiKeyCredentialsDict",
    "AuthParameter",
    "AuthParameterDict",
    "AuthenticationConfig",
    "AuthenticationConfigDict",
    "BasicAuthCredentialsModel",
    "BasicAuthCredentialsModelDict",
    "CancelFlowExecutionsRequest",
    "CancelFlowExecutionsRequestDict",
    "CancelFlowExecutionsResponse",
    "CancelFlowExecutionsResponseDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "ConnectorAuthenticationException",
    "ConnectorAuthenticationExceptionDict",
    "ConnectorAuthenticationExceptionError",
    "ConnectorAuthenticationExceptionErrorDict",
    "ConnectorConfiguration",
    "ConnectorConfigurationDict",
    "ConnectorDetail",
    "ConnectorDetailDict",
    "ConnectorEntity",
    "ConnectorEntityDict",
    "ConnectorEntityField",
    "ConnectorEntityFieldDict",
    "ConnectorMetadata",
    "ConnectorMetadataDict",
    "ConnectorOAuthRequest",
    "ConnectorOAuthRequestDict",
    "ConnectorOperator",
    "ConnectorOperatorDict",
    "ConnectorProfile",
    "ConnectorProfileConfig",
    "ConnectorProfileConfigDict",
    "ConnectorProfileCredentials",
    "ConnectorProfileCredentialsDict",
    "ConnectorProfileDict",
    "ConnectorProfileProperties",
    "ConnectorProfilePropertiesDict",
    "ConnectorProvisioningConfig",
    "ConnectorProvisioningConfigDict",
    "ConnectorRuntimeSetting",
    "ConnectorRuntimeSettingDict",
    "ConnectorServerException",
    "ConnectorServerExceptionDict",
    "ConnectorServerExceptionError",
    "ConnectorServerExceptionErrorDict",
    "CreateConnectorProfileRequest",
    "CreateConnectorProfileRequestDict",
    "CreateConnectorProfileResponse",
    "CreateConnectorProfileResponseDict",
    "CreateFlowRequest",
    "CreateFlowRequestDict",
    "CreateFlowResponse",
    "CreateFlowResponseDict",
    "CustomAuthConfig",
    "CustomAuthConfigDict",
    "CustomAuthCredentials",
    "CustomAuthCredentialsDict",
    "CustomConnectorDestinationProperties",
    "CustomConnectorDestinationPropertiesDict",
    "CustomConnectorProfileCredentials",
    "CustomConnectorProfileCredentialsDict",
    "CustomConnectorProfileProperties",
    "CustomConnectorProfilePropertiesDict",
    "CustomConnectorSourceProperties",
    "CustomConnectorSourcePropertiesDict",
    "CustomerProfilesDestinationProperties",
    "CustomerProfilesDestinationPropertiesDict",
    "DataTransferApi",
    "DataTransferApiDict",
    "DatadogConnectorProfileCredentials",
    "DatadogConnectorProfileCredentialsDict",
    "DatadogConnectorProfileProperties",
    "DatadogConnectorProfilePropertiesDict",
    "DatadogSourceProperties",
    "DatadogSourcePropertiesDict",
    "DeleteConnectorProfileRequest",
    "DeleteConnectorProfileRequestDict",
    "DeleteFlowRequest",
    "DeleteFlowRequestDict",
    "DescribeConnectorEntityRequest",
    "DescribeConnectorEntityRequestDict",
    "DescribeConnectorEntityResponse",
    "DescribeConnectorEntityResponseDict",
    "DescribeConnectorProfilesRequest",
    "DescribeConnectorProfilesRequestDict",
    "DescribeConnectorProfilesResponse",
    "DescribeConnectorProfilesResponseDict",
    "DescribeConnectorRequest",
    "DescribeConnectorRequestDict",
    "DescribeConnectorResponse",
    "DescribeConnectorResponseDict",
    "DescribeConnectorsRequest",
    "DescribeConnectorsRequestDict",
    "DescribeConnectorsResponse",
    "DescribeConnectorsResponseDict",
    "DescribeFlowExecutionRecordsRequest",
    "DescribeFlowExecutionRecordsRequestDict",
    "DescribeFlowExecutionRecordsResponse",
    "DescribeFlowExecutionRecordsResponseDict",
    "DescribeFlowRequest",
    "DescribeFlowRequestDict",
    "DescribeFlowResponse",
    "DescribeFlowResponseDict",
    "DestinationConnectorProperties",
    "DestinationConnectorPropertiesDict",
    "DestinationFieldProperties",
    "DestinationFieldPropertiesDict",
    "DestinationFlowConfig",
    "DestinationFlowConfigDict",
    "DynatraceConnectorProfileCredentials",
    "DynatraceConnectorProfileCredentialsDict",
    "DynatraceConnectorProfileProperties",
    "DynatraceConnectorProfilePropertiesDict",
    "DynatraceSourceProperties",
    "DynatraceSourcePropertiesDict",
    "ErrorHandlingConfig",
    "ErrorHandlingConfigDict",
    "ErrorInfo",
    "ErrorInfoDict",
    "EventBridgeDestinationProperties",
    "EventBridgeDestinationPropertiesDict",
    "ExecutionDetails",
    "ExecutionDetailsDict",
    "ExecutionRecord",
    "ExecutionRecordDict",
    "ExecutionResult",
    "ExecutionResultDict",
    "FieldTypeDetails",
    "FieldTypeDetailsDict",
    "FlowDefinition",
    "FlowDefinitionDict",
    "GlueDataCatalogConfig",
    "GlueDataCatalogConfigDict",
    "GoogleAnalyticsConnectorProfileCredentials",
    "GoogleAnalyticsConnectorProfileCredentialsDict",
    "GoogleAnalyticsMetadata",
    "GoogleAnalyticsMetadataDict",
    "GoogleAnalyticsSourceProperties",
    "GoogleAnalyticsSourcePropertiesDict",
    "HoneycodeConnectorProfileCredentials",
    "HoneycodeConnectorProfileCredentialsDict",
    "HoneycodeDestinationProperties",
    "HoneycodeDestinationPropertiesDict",
    "HoneycodeMetadata",
    "HoneycodeMetadataDict",
    "IncrementalPullConfig",
    "IncrementalPullConfigDict",
    "InforNexusConnectorProfileCredentials",
    "InforNexusConnectorProfileCredentialsDict",
    "InforNexusConnectorProfileProperties",
    "InforNexusConnectorProfilePropertiesDict",
    "InforNexusSourceProperties",
    "InforNexusSourcePropertiesDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "LambdaConnectorProvisioningConfig",
    "LambdaConnectorProvisioningConfigDict",
    "ListConnectorEntitiesRequest",
    "ListConnectorEntitiesRequestDict",
    "ListConnectorEntitiesResponse",
    "ListConnectorEntitiesResponseDict",
    "ListConnectorsRequest",
    "ListConnectorsRequestDict",
    "ListConnectorsResponse",
    "ListConnectorsResponseDict",
    "ListFlowsRequest",
    "ListFlowsRequestDict",
    "ListFlowsResponse",
    "ListFlowsResponseDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "MarketoConnectorProfileCredentials",
    "MarketoConnectorProfileCredentialsDict",
    "MarketoConnectorProfileProperties",
    "MarketoConnectorProfilePropertiesDict",
    "MarketoDestinationProperties",
    "MarketoDestinationPropertiesDict",
    "MarketoSourceProperties",
    "MarketoSourcePropertiesDict",
    "MetadataCatalogConfig",
    "MetadataCatalogConfigDict",
    "MetadataCatalogDetail",
    "MetadataCatalogDetailDict",
    "OAuth2CredentialsModel",
    "OAuth2CredentialsModelDict",
    "OAuth2CustomParameter",
    "OAuth2CustomParameterDict",
    "OAuth2Defaults",
    "OAuth2DefaultsDict",
    "OAuth2Properties",
    "OAuth2PropertiesDict",
    "OAuthCredentials",
    "OAuthCredentialsDict",
    "OAuthProperties",
    "OAuthPropertiesDict",
    "PardotConnectorProfileCredentials",
    "PardotConnectorProfileCredentialsDict",
    "PardotConnectorProfileProperties",
    "PardotConnectorProfilePropertiesDict",
    "PardotSourceProperties",
    "PardotSourcePropertiesDict",
    "PrefixConfig",
    "PrefixConfigDict",
    "PrivateConnectionProvisioningState",
    "PrivateConnectionProvisioningStateDict",
    "Range",
    "RangeDict",
    "RedshiftConnectorProfileCredentials",
    "RedshiftConnectorProfileCredentialsDict",
    "RedshiftConnectorProfileProperties",
    "RedshiftConnectorProfilePropertiesDict",
    "RedshiftDestinationProperties",
    "RedshiftDestinationPropertiesDict",
    "RegisterConnectorRequest",
    "RegisterConnectorRequestDict",
    "RegisterConnectorResponse",
    "RegisterConnectorResponseDict",
    "RegistrationOutput",
    "RegistrationOutputDict",
    "ResetConnectorMetadataCacheRequest",
    "ResetConnectorMetadataCacheRequestDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "S3DestinationProperties",
    "S3DestinationPropertiesDict",
    "S3InputFormatConfig",
    "S3InputFormatConfigDict",
    "S3OutputFormatConfig",
    "S3OutputFormatConfigDict",
    "S3SourceProperties",
    "S3SourcePropertiesDict",
    "SalesforceConnectorProfileCredentials",
    "SalesforceConnectorProfileCredentialsDict",
    "SalesforceConnectorProfileProperties",
    "SalesforceConnectorProfilePropertiesDict",
    "SalesforceDestinationProperties",
    "SalesforceDestinationPropertiesDict",
    "SalesforceMetadata",
    "SalesforceMetadataDict",
    "SalesforceSourceProperties",
    "SalesforceSourcePropertiesDict",
    "SapoDataConnectorProfileCredentials",
    "SapoDataConnectorProfileCredentialsDict",
    "SapoDataConnectorProfileProperties",
    "SapoDataConnectorProfilePropertiesDict",
    "SapoDataDestinationProperties",
    "SapoDataDestinationPropertiesDict",
    "SapoDataPaginationConfig",
    "SapoDataPaginationConfigDict",
    "SapoDataParallelismConfig",
    "SapoDataParallelismConfigDict",
    "SapoDataSourceProperties",
    "SapoDataSourcePropertiesDict",
    "ScheduledTriggerProperties",
    "ScheduledTriggerPropertiesDict",
    "ServiceNowConnectorProfileCredentials",
    "ServiceNowConnectorProfileCredentialsDict",
    "ServiceNowConnectorProfileProperties",
    "ServiceNowConnectorProfilePropertiesDict",
    "ServiceNowSourceProperties",
    "ServiceNowSourcePropertiesDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "SingularConnectorProfileCredentials",
    "SingularConnectorProfileCredentialsDict",
    "SingularSourceProperties",
    "SingularSourcePropertiesDict",
    "SlackConnectorProfileCredentials",
    "SlackConnectorProfileCredentialsDict",
    "SlackConnectorProfileProperties",
    "SlackConnectorProfilePropertiesDict",
    "SlackMetadata",
    "SlackMetadataDict",
    "SlackSourceProperties",
    "SlackSourcePropertiesDict",
    "SnowflakeConnectorProfileCredentials",
    "SnowflakeConnectorProfileCredentialsDict",
    "SnowflakeConnectorProfileProperties",
    "SnowflakeConnectorProfilePropertiesDict",
    "SnowflakeDestinationProperties",
    "SnowflakeDestinationPropertiesDict",
    "SnowflakeMetadata",
    "SnowflakeMetadataDict",
    "SourceConnectorProperties",
    "SourceConnectorPropertiesDict",
    "SourceFieldProperties",
    "SourceFieldPropertiesDict",
    "SourceFlowConfig",
    "SourceFlowConfigDict",
    "StartFlowRequest",
    "StartFlowRequestDict",
    "StartFlowResponse",
    "StartFlowResponseDict",
    "StopFlowRequest",
    "StopFlowRequestDict",
    "StopFlowResponse",
    "StopFlowResponseDict",
    "SuccessResponseHandlingConfig",
    "SuccessResponseHandlingConfigDict",
    "SupportedFieldTypeDetails",
    "SupportedFieldTypeDetailsDict",
    "TagsRequest",
    "TagsRequestDict",
    "Task",
    "TaskDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "TrendmicroConnectorProfileCredentials",
    "TrendmicroConnectorProfileCredentialsDict",
    "TrendmicroSourceProperties",
    "TrendmicroSourcePropertiesDict",
    "TriggerConfig",
    "TriggerConfigDict",
    "TriggerProperties",
    "TriggerPropertiesDict",
    "UnregisterConnectorRequest",
    "UnregisterConnectorRequestDict",
    "UnsupportedOperationException",
    "UnsupportedOperationExceptionDict",
    "UnsupportedOperationExceptionError",
    "UnsupportedOperationExceptionErrorDict",
    "UpdateConnectorProfileRequest",
    "UpdateConnectorProfileRequestDict",
    "UpdateConnectorProfileResponse",
    "UpdateConnectorProfileResponseDict",
    "UpdateConnectorRegistrationRequest",
    "UpdateConnectorRegistrationRequestDict",
    "UpdateConnectorRegistrationResponse",
    "UpdateConnectorRegistrationResponseDict",
    "UpdateFlowRequest",
    "UpdateFlowRequestDict",
    "UpdateFlowResponse",
    "UpdateFlowResponseDict",
    "UpsolverDestinationProperties",
    "UpsolverDestinationPropertiesDict",
    "UpsolverS3OutputFormatConfig",
    "UpsolverS3OutputFormatConfigDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "VeevaConnectorProfileCredentials",
    "VeevaConnectorProfileCredentialsDict",
    "VeevaConnectorProfileProperties",
    "VeevaConnectorProfilePropertiesDict",
    "VeevaSourceProperties",
    "VeevaSourcePropertiesDict",
    "ZendeskConnectorProfileCredentials",
    "ZendeskConnectorProfileCredentialsDict",
    "ZendeskConnectorProfileProperties",
    "ZendeskConnectorProfilePropertiesDict",
    "ZendeskDestinationProperties",
    "ZendeskDestinationPropertiesDict",
    "ZendeskMetadata",
    "ZendeskMetadataDict",
    "ZendeskSourceProperties",
    "ZendeskSourcePropertiesDict",
]
