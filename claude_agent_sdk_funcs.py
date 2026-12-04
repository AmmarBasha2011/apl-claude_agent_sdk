"""مولّد تلقائياً — مكتبة claude_agent_sdk لـ APL.

مكتبة claude_agent_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية claude_agent_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLAUDE_AGENT_SDK_FUNCS = {
    "كلاود_اجينت_سدك_أنواع_SDK_سيسيون_معلومات": "claude_agent_sdk.types.SDKSessionInfo",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_إيقاف_تاسك_ريكويست": "claude_agent_sdk.types.SDKControlStopTaskRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_بيرميسيون_ريكويست": "claude_agent_sdk.types.SDKControlPermissionRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_ريسبونس": "claude_agent_sdk.types.SDKControlResponse",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_ريكويست": "claude_agent_sdk.types.SDKControlRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_ريويند_فيليس_ريكويست": "claude_agent_sdk.types.SDKControlRewindFilesRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_ضبط_بيرميسيون_نمط_ريكويست": "claude_agent_sdk.types.SDKControlSetPermissionModeRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_مكب_توجل_ريكويست": "claude_agent_sdk.types.SDKControlMcpToggleRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_مكب_ريكونيكت_ريكويست": "claude_agent_sdk.types.SDKControlMcpReconnectRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_مكب_ميساج_ريكويست": "claude_agent_sdk.types.SDKControlMcpMessageRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_ينتيروبت_ريكويست": "claude_agent_sdk.types.SDKControlInterruptRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_كونترول_ينيتياليز_ريكويست": "claude_agent_sdk.types.SDKControlInitializeRequest",
    "كلاود_اجينت_سدك_أنواع_SDK_هوك_رد_نداء_ريكويست": "claude_agent_sdk.types.SDKHookCallbackRequest",
    "كلاود_اجينت_سدك_أنواع_أساس_هوك_ينبوت": "claude_agent_sdk.types.BaseHookInput",
    "كلاود_اجينت_سدك_أنواع_إيقاف_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.StopHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_إيقاف_هوك_ينبوت": "claude_agent_sdk.types.StopHookInput",
    "كلاود_اجينت_سدك_أنواع_اجينت_ديفينيتيون": "claude_agent_sdk.types.AgentDefinition",
    "كلاود_اجينت_سدك_أنواع_اسيستانت_ميساج": "claude_agent_sdk.types.AssistantMessage",
    "كلاود_اجينت_سدك_أنواع_اسينك_هوك_JSON_اوتبوت": "claude_agent_sdk.types.AsyncHookJSONOutput",
    "كلاود_اجينت_سدك_أنواع_باكجراوند_تاسك_سوماري": "claude_agent_sdk.types.BackgroundTaskSummary",
    "كلاود_اجينت_سدك_أنواع_بر_تول_وس_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PreToolUseHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بر_تول_وس_هوك_ينبوت": "claude_agent_sdk.types.PreToolUseHookInput",
    "كلاود_اجينت_سدك_أنواع_بر_كومباكت_هوك_ينبوت": "claude_agent_sdk.types.PreCompactHookInput",
    "كلاود_اجينت_سدك_أنواع_بر_موديل_سويتش_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PreModelSwitchHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بوست_تول_باتش_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PostToolBatchHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بوست_تول_وس_فيلور_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PostToolUseFailureHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بوست_تول_وس_فيلور_هوك_ينبوت": "claude_agent_sdk.types.PostToolUseFailureHookInput",
    "كلاود_اجينت_سدك_أنواع_بوست_تول_وس_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PostToolUseHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بوست_تول_وس_هوك_ينبوت": "claude_agent_sdk.types.PostToolUseHookInput",
    "كلاود_اجينت_سدك_أنواع_بوست_موديل_سويتش_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PostModelSwitchHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_حدّث": "claude_agent_sdk.types.PermissionUpdate",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_حدّث_إلى_قاموس": "claude_agent_sdk.types.PermissionUpdate.to_dict",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_حدّث_فروم_قاموس": "claude_agent_sdk.types.PermissionUpdate.from_dict",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_دينيد_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PermissionDeniedHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_رول_قيمة": "claude_agent_sdk.types.PermissionRuleValue",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_ريكويست_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.PermissionRequestHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_ريكويست_هوك_ينبوت": "claude_agent_sdk.types.PermissionRequestHookInput",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_نتيجة_الو": "claude_agent_sdk.types.PermissionResultAllow",
    "كلاود_اجينت_سدك_أنواع_بيرميسيون_نتيجة_ديني": "claude_agent_sdk.types.PermissionResultDeny",
    "كلاود_اجينت_سدك_أنواع_تاسك_بروجريس_ميساج": "claude_agent_sdk.types.TaskProgressMessage",
    "كلاود_اجينت_سدك_أنواع_تاسك_بودجيت": "claude_agent_sdk.types.TaskBudget",
    "كلاود_اجينت_سدك_أنواع_تاسك_ستارتيد_ميساج": "claude_agent_sdk.types.TaskStartedMessage",
    "كلاود_اجينت_سدك_أنواع_تاسك_نوتيفيكاتيون_ميساج": "claude_agent_sdk.types.TaskNotificationMessage",
    "كلاود_اجينت_سدك_أنواع_تاسك_وبداتيد_ميساج": "claude_agent_sdk.types.TaskUpdatedMessage",
    "كلاود_اجينت_سدك_أنواع_تاسك_وساج": "claude_agent_sdk.types.TaskUsage",
    "كلاود_اجينت_سدك_أنواع_تدفق_يفينت": "claude_agent_sdk.types.StreamEvent",
    "كلاود_اجينت_سدك_أنواع_تزامن_هوك_JSON_اوتبوت": "claude_agent_sdk.types.SyncHookJSONOutput",
    "كلاود_اجينت_سدك_أنواع_تول_بيرميسيون_كونتيكست": "claude_agent_sdk.types.ToolPermissionContext",
    "كلاود_اجينت_سدك_أنواع_تول_نتيجة_بلوك": "claude_agent_sdk.types.ToolResultBlock",
    "كلاود_اجينت_سدك_أنواع_تول_وس_بلوك": "claude_agent_sdk.types.ToolUseBlock",
    "كلاود_اجينت_سدك_أنواع_تولس_بريسيت": "claude_agent_sdk.types.ToolsPreset",
    "كلاود_اجينت_سدك_أنواع_ثينكينج_إعداد_ادابتيف": "claude_agent_sdk.types.ThinkingConfigAdaptive",
    "كلاود_اجينت_سدك_أنواع_ثينكينج_إعداد_ديسابليد": "claude_agent_sdk.types.ThinkingConfigDisabled",
    "كلاود_اجينت_سدك_أنواع_ثينكينج_إعداد_ينابليد": "claude_agent_sdk.types.ThinkingConfigEnabled",
    "كلاود_اجينت_سدك_أنواع_ثينكينج_بلوك": "claude_agent_sdk.types.ThinkingBlock",
    "كلاود_اجينت_سدك_أنواع_ديفيريد_تول_وس": "claude_agent_sdk.types.DeferredToolUse",
    "كلاود_اجينت_سدك_أنواع_ساندبوكس_سيتينجس": "claude_agent_sdk.types.SandboxSettings",
    "كلاود_اجينت_سدك_أنواع_ساندبوكس_نيتورك_إعداد": "claude_agent_sdk.types.SandboxNetworkConfig",
    "كلاود_اجينت_سدك_أنواع_سدك_بلوجين_إعداد": "claude_agent_sdk.types.SdkPluginConfig",
    "كلاود_اجينت_سدك_أنواع_سوباجينت_إيقاف_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.SubagentStopHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_سوباجينت_إيقاف_هوك_ينبوت": "claude_agent_sdk.types.SubagentStopHookInput",
    "كلاود_اجينت_سدك_أنواع_سوباجينت_بدء_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.SubagentStartHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_سوباجينت_بدء_هوك_ينبوت": "claude_agent_sdk.types.SubagentStartHookInput",
    "كلاود_اجينت_سدك_أنواع_سيرفير_تول_نتيجة_بلوك": "claude_agent_sdk.types.ServerToolResultBlock",
    "كلاود_اجينت_سدك_أنواع_سيرفير_تول_وس_بلوك": "claude_agent_sdk.types.ServerToolUseBlock",
    "كلاود_اجينت_سدك_أنواع_سيستيم_برومبت_بريسيت": "claude_agent_sdk.types.SystemPromptPreset",
    "كلاود_اجينت_سدك_أنواع_سيستيم_برومبت_كوستوم": "claude_agent_sdk.types.SystemPromptCustom",
    "كلاود_اجينت_سدك_أنواع_سيستيم_برومبت_ملف": "claude_agent_sdk.types.SystemPromptFile",
    "كلاود_اجينت_سدك_أنواع_سيستيم_ميساج": "claude_agent_sdk.types.SystemMessage",
    "كلاود_اجينت_سدك_أنواع_سيستيم_ينيت_بلوجين": "claude_agent_sdk.types.SystemInitPlugin",
    "كلاود_اجينت_سدك_أنواع_سيستيم_ينيت_بلوجين_خطأ": "claude_agent_sdk.types.SystemInitPluginError",
    "كلاود_اجينت_سدك_أنواع_سيستيم_ينيت_بيانات": "claude_agent_sdk.types.SystemInitData",
    "كلاود_اجينت_سدك_أنواع_سيستيم_ينيت_مكب_سيرفير": "claude_agent_sdk.types.SystemInitMcpServer",
    "كلاود_اجينت_سدك_أنواع_سيسيون_بدء_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.SessionStartHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور": "claude_agent_sdk.types.SessionStore",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_ألحق": "claude_agent_sdk.types.SessionStore.append",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_احذف": "claude_agent_sdk.types.SessionStore.delete",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_حمّل": "claude_agent_sdk.types.SessionStore.load",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_قائمة_سوبكيس": "claude_agent_sdk.types.SessionStore.list_subkeys",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_قائمة_سيسيون_سوماريس": "claude_agent_sdk.types.SessionStore.list_session_summaries",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_قائمة_سيسيونس": "claude_agent_sdk.types.SessionStore.list_sessions",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_قائمة_ينتري": "claude_agent_sdk.types.SessionStoreListEntry",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ستور_ينتري": "claude_agent_sdk.types.SessionStoreEntry",
    "كلاود_اجينت_سدك_أنواع_سيسيون_سوماري_ينتري": "claude_agent_sdk.types.SessionSummaryEntry",
    "كلاود_اجينت_سدك_أنواع_سيسيون_قائمة_سوبكيس_مفتاح": "claude_agent_sdk.types.SessionListSubkeysKey",
    "كلاود_اجينت_سدك_أنواع_سيسيون_كرون_سوماري": "claude_agent_sdk.types.SessionCronSummary",
    "كلاود_اجينت_سدك_أنواع_سيسيون_مفتاح": "claude_agent_sdk.types.SessionKey",
    "كلاود_اجينت_سدك_أنواع_سيسيون_ميساج": "claude_agent_sdk.types.SessionMessage",
    "كلاود_اجينت_سدك_أنواع_كان_وس_تول_شادويد_وارنينج": "claude_agent_sdk.types.CanUseToolShadowedWarning",
    "كلاود_اجينت_سدك_أنواع_كلاود_اجينت_خيارات": "claude_agent_sdk.types.ClaudeAgentOptions",
    "كلاود_اجينت_سدك_أنواع_كود_تشانجيد_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.CwdChangedHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_كونترول_خطأ_ريسبونس": "claude_agent_sdk.types.ControlErrorResponse",
    "كلاود_اجينت_سدك_أنواع_كونترول_ريسبونس": "claude_agent_sdk.types.ControlResponse",
    "كلاود_اجينت_سدك_أنواع_كونتيكست_وساج_ريسبونس": "claude_agent_sdk.types.ContextUsageResponse",
    "كلاود_اجينت_سدك_أنواع_كونتيكست_وساج_كاتيجوري": "claude_agent_sdk.types.ContextUsageCategory",
    "كلاود_اجينت_سدك_أنواع_كونفيرساتيون_ريسيت_ميساج": "claude_agent_sdk.types.ConversationResetMessage",
    "كلاود_اجينت_سدك_أنواع_معدل_حد_معلومات": "claude_agent_sdk.types.RateLimitInfo",
    "كلاود_اجينت_سدك_أنواع_معدل_حد_يفينت": "claude_agent_sdk.types.RateLimitEvent",
    "كلاود_اجينت_سدك_أنواع_مكب_SSE_سيرفير_إعداد": "claude_agent_sdk.types.McpSSEServerConfig",
    "كلاود_اجينت_سدك_أنواع_مكب_تول_انوتاتيونس": "claude_agent_sdk.types.McpToolAnnotations",
    "كلاود_اجينت_سدك_أنواع_مكب_تول_معلومات": "claude_agent_sdk.types.McpToolInfo",
    "كلاود_اجينت_سدك_أنواع_مكب_ستاتوس_ريسبونس": "claude_agent_sdk.types.McpStatusResponse",
    "كلاود_اجينت_سدك_أنواع_مكب_ستديو_سيرفير_إعداد": "claude_agent_sdk.types.McpStdioServerConfig",
    "كلاود_اجينت_سدك_أنواع_مكب_سدك_سيرفير_إعداد": "claude_agent_sdk.types.McpSdkServerConfig",
    "كلاود_اجينت_سدك_أنواع_مكب_سدك_سيرفير_إعداد_ستاتوس": "claude_agent_sdk.types.McpSdkServerConfigStatus",
    "كلاود_اجينت_سدك_أنواع_مكب_سيرفير_ستاتوس": "claude_agent_sdk.types.McpServerStatus",
    "كلاود_اجينت_سدك_أنواع_مكب_سيرفير_معلومات": "claude_agent_sdk.types.McpServerInfo",
    "كلاود_اجينت_سدك_أنواع_مكب_كلاود_AI_بروكسي_سيرفير_إعداد": "claude_agent_sdk.types.McpClaudeAIProxyServerConfig",
    "كلاود_اجينت_سدك_أنواع_مكب_هتب_سيرفير_إعداد": "claude_agent_sdk.types.McpHttpServerConfig",
    "كلاود_اجينت_سدك_أنواع_ملف_تشانجيد_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.FileChangedHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_موديل_وساج": "claude_agent_sdk.types.ModelUsage",
    "كلاود_اجينت_سدك_أنواع_ميرور_خطأ_ميساج": "claude_agent_sdk.types.MirrorErrorMessage",
    "كلاود_اجينت_سدك_أنواع_ميساج_ديسبلي_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.MessageDisplayHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_ميساج_وريجين": "claude_agent_sdk.types.MessageOrigin",
    "كلاود_اجينت_سدك_أنواع_نتيجة_ميساج": "claude_agent_sdk.types.ResultMessage",
    "كلاود_اجينت_سدك_أنواع_نص_بلوك": "claude_agent_sdk.types.TextBlock",
    "كلاود_اجينت_سدك_أنواع_نوتيفيكاتيون_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.NotificationHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_نوتيفيكاتيون_هوك_ينبوت": "claude_agent_sdk.types.NotificationHookInput",
    "كلاود_اجينت_سدك_أنواع_هوك_كونتيكست": "claude_agent_sdk.types.HookContext",
    "كلاود_اجينت_سدك_أنواع_هوك_ماتشير": "claude_agent_sdk.types.HookMatcher",
    "كلاود_اجينت_سدك_أنواع_هوك_يفورت": "claude_agent_sdk.types.HookEffort",
    "كلاود_اجينت_سدك_أنواع_هوك_يفينت_ميساج": "claude_agent_sdk.types.HookEventMessage",
    "كلاود_اجينت_سدك_أنواع_وركتري_إنشاء_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.WorktreeCreateHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_وسير_برومبت_سوبميت_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.UserPromptSubmitHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_وسير_برومبت_سوبميت_هوك_ينبوت": "claude_agent_sdk.types.UserPromptSubmitHookInput",
    "كلاود_اجينت_سدك_أنواع_وسير_برومبت_يكسبانسيون_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.UserPromptExpansionHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_وسير_ميساج": "claude_agent_sdk.types.UserMessage",
    "كلاود_اجينت_سدك_أنواع_يليسيتاتيون_نتيجة_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.ElicitationResultHookSpecificOutput",
    "كلاود_اجينت_سدك_أنواع_يليسيتاتيون_هوك_سبيسيفيك_اوتبوت": "claude_agent_sdk.types.ElicitationHookSpecificOutput",
    "كلاود_اجينت_سدك_إنشاء_سدك_مكب_سيرفير": "claude_agent_sdk.create_sdk_mcp_server",
    "كلاود_اجينت_سدك_تول": "claude_agent_sdk.tool",
    "كلاود_اجينت_سدك_تول_انوتاتيونس": "claude_agent_sdk.ToolAnnotations",
    "كلاود_اجينت_سدك_سدك_مكب_تول": "claude_agent_sdk.SdkMcpTool",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت": "claude_agent_sdk.client.ClaudeSDKClient",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_إيقاف_تاسك": "claude_agent_sdk.client.ClaudeSDKClient.stop_task",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_توجل_مكب_سيرفير": "claude_agent_sdk.client.ClaudeSDKClient.toggle_mcp_server",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_جلب_سيرفير_معلومات": "claude_agent_sdk.client.ClaudeSDKClient.get_server_info",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_جلب_كونتيكست_وساج": "claude_agent_sdk.client.ClaudeSDKClient.get_context_usage",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_جلب_مكب_ستاتوس": "claude_agent_sdk.client.ClaudeSDKClient.get_mcp_status",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ديسكونيكت": "claude_agent_sdk.client.ClaudeSDKClient.disconnect",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ريسيف_ريسبونس": "claude_agent_sdk.client.ClaudeSDKClient.receive_response",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ريسيف_ميساجيس": "claude_agent_sdk.client.ClaudeSDKClient.receive_messages",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ريكونيكت_مكب_سيرفير": "claude_agent_sdk.client.ClaudeSDKClient.reconnect_mcp_server",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ريويند_فيليس": "claude_agent_sdk.client.ClaudeSDKClient.rewind_files",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ضبط_بيرميسيون_نمط": "claude_agent_sdk.client.ClaudeSDKClient.set_permission_mode",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ضبط_موديل": "claude_agent_sdk.client.ClaudeSDKClient.set_model",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_كونيكت": "claude_agent_sdk.client.ClaudeSDKClient.connect",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_كويري": "claude_agent_sdk.client.ClaudeSDKClient.query",
    "كلاود_اجينت_سدك_كلينت_كلاود_SDK_كلينت_ينتيروبت": "claude_agent_sdk.client.ClaudeSDKClient.interrupt",
}

CLAUDE_AGENT_SDK_CONSTS = {
    "كلاود_اجينت_سدك_TYPE_تشيكينج": "claude_agent_sdk.TYPE_CHECKING",
    "كلاود_اجينت_سدك_أنواع_TYPE_تشيكينج": "claude_agent_sdk.types.TYPE_CHECKING",
    "كلاود_اجينت_سدك_كلينت_TYPE_تشيكينج": "claude_agent_sdk.client.TYPE_CHECKING",
}

IMPORT_MODULES = ['claude_agent_sdk', 'claude_agent_sdk.client', 'claude_agent_sdk.query', 'claude_agent_sdk.types']
IMPORT_CHECK = r"(?<![\w.])(?:claude_agent_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLAUDE_AGENT_SDK_HELP = [
    "# claude_agent_sdk - مكتبة claude_agent_sdk للغة APL",
]

_CLAUDE_AGENT_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _claude_agent_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLAUDE_AGENT_SDK_CONSTS:
        return CLAUDE_AGENT_SDK_CONSTS[word]
    if word in CLAUDE_AGENT_SDK_FUNCS:
        return CLAUDE_AGENT_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLAUDE_AGENT_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLAUDE_AGENT_SDK_TOKEN.sub(_claude_agent_sdk_replace, text)
