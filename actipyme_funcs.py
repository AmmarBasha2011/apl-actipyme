"""مولّد تلقائياً — مكتبة actipyme لـ APL.

مكتبة actipyme للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية actipyme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACTIPYME_FUNCS = {
    "اكتيبيم_ابي_استثناء": "actipyme.ApiException",
    "اكتيبيم_ابي_كلينت": "actipyme.ApiClient",
    "اكتيبيم_ابي_كلينت_جلب_أنواع_من_ورك": "actipyme.ApiClient.get_types_of_work",
    "اكتيبيم_ابي_كلينت_جلب_افتراضي_نوع_من_ورك": "actipyme.ApiClient.get_default_type_of_work",
    "اكتيبيم_ابي_كلينت_جلب_افتراضي_وقت_زون_جمّع": "actipyme.ApiClient.get_default_time_zone_group",
    "اكتيبيم_ابي_كلينت_جلب_بتوجيكتس": "actipyme.ApiClient.get_ptojects",
    "اكتيبيم_ابي_كلينت_جلب_بروجيكت_حسب_يد": "actipyme.ApiClient.get_project_by_id",
    "اكتيبيم_ابي_كلينت_جلب_بروجيكت_كومينتس": "actipyme.ApiClient.get_project_comments",
    "اكتيبيم_ابي_كلينت_جلب_تاسك_حسب_يد": "actipyme.ApiClient.get_task_by_id",
    "اكتيبيم_ابي_كلينت_جلب_تاسك_كومينتس": "actipyme.ApiClient.get_task_comments",
    "اكتيبيم_ابي_كلينت_جلب_تاسكس": "actipyme.ApiClient.get_tasks",
    "اكتيبيم_ابي_كلينت_جلب_تيميتراك": "actipyme.ApiClient.get_timetrack",
    "اكتيبيم_ابي_كلينت_جلب_ديبارتمينت_حسب_يد": "actipyme.ApiClient.get_department_by_id",
    "اكتيبيم_ابي_كلينت_جلب_ديبارتمينتس": "actipyme.ApiClient.get_departments",
    "اكتيبيم_ابي_كلينت_جلب_سينجل_تيميتراك": "actipyme.ApiClient.get_single_timetrack",
    "اكتيبيم_ابي_كلينت_جلب_كوستومير": "actipyme.ApiClient.get_customer",
    "اكتيبيم_ابي_كلينت_جلب_كوستومير_كومينتس": "actipyme.ApiClient.get_customer_comments",
    "اكتيبيم_ابي_كلينت_جلب_كوستوميرس": "actipyme.ApiClient.get_customers",
    "اكتيبيم_ابي_كلينت_جلب_ليفيتيب_حسب_يد": "actipyme.ApiClient.get_leavetype_by_id",
    "اكتيبيم_ابي_كلينت_جلب_ليفيتيبيس": "actipyme.ApiClient.get_leavetypes",
    "اكتيبيم_ابي_كلينت_جلب_ليفيتيم": "actipyme.ApiClient.get_leavetime",
    "اكتيبيم_ابي_كلينت_جلب_معلومات": "actipyme.ApiClient.get_info",
    "اكتيبيم_ابي_كلينت_جلب_مي": "actipyme.ApiClient.get_me",
    "اكتيبيم_ابي_كلينت_جلب_نوع_من_ورك_حسب_يد": "actipyme.ApiClient.get_type_of_work_by_id",
    "اكتيبيم_ابي_كلينت_جلب_هوكس": "actipyme.ApiClient.get_hooks",
    "اكتيبيم_ابي_كلينت_جلب_وركفلو_ستاتوس_حسب_يد": "actipyme.ApiClient.get_workflow_status_by_id",
    "اكتيبيم_ابي_كلينت_جلب_وركفلو_ستاتوسيس": "actipyme.ApiClient.get_workflow_statuses",
    "اكتيبيم_ابي_كلينت_جلب_وسير_حسب_يد": "actipyme.ApiClient.get_user_by_id",
    "اكتيبيم_ابي_كلينت_جلب_وسير_ستشيدول": "actipyme.ApiClient.get_user_schedule",
    "اكتيبيم_ابي_كلينت_جلب_وسيرس": "actipyme.ApiClient.get_users",
    "اكتيبيم_ابي_كلينت_جلب_وقت_زون_جراوبس": "actipyme.ApiClient.get_time_zone_groups",
    "اكتيبيم_ابي_كلينت_جلب_وقت_زون_جمّع_حسب_يد": "actipyme.ApiClient.get_time_zone_group_by_id",
    "اكتيبيم_ابي_كلينت_كو_إلى_بارامس": "actipyme.ApiClient.kw_to_params",
    "اكتيبيم_موديلس_ابي_خطأ": "actipyme.models.ApiError",
    "اكتيبيم_موديلس_ابي_موديل": "actipyme.models.ApiModel",
    "اكتيبيم_موديلس_الويد_اكتيون": "actipyme.models.AllowedAction",
    "اكتيبيم_موديلس_بروجيكت": "actipyme.models.Project",
    "اكتيبيم_موديلس_بروجيكت_قائمة": "actipyme.models.ProjectList",
    "اكتيبيم_موديلس_بروجيكت_ويث_الويد_اكتيونس": "actipyme.models.ProjectWithAllowedActions",
    "اكتيبيم_موديلس_تاسك": "actipyme.models.Task",
    "اكتيبيم_موديلس_تاسك_ستاتوس": "actipyme.models.TaskStatus",
    "اكتيبيم_موديلس_تاسك_قائمة": "actipyme.models.TaskList",
    "اكتيبيم_موديلس_تاسك_ويث_الويد_اكتيونس": "actipyme.models.TaskWithAllowedActions",
    "اكتيبيم_موديلس_ديبارتمينت": "actipyme.models.Department",
    "اكتيبيم_موديلس_ديبارتمينت_قائمة": "actipyme.models.DepartmentList",
    "اكتيبيم_موديلس_سيرياليز_تاريخ": "actipyme.models.serialize_date",
    "اكتيبيم_موديلس_سيرياليز_تاريخ_ووقت": "actipyme.models.serialize_datetime",
    "اكتيبيم_موديلس_سيرياليز_دقائق_فرق": "actipyme.models.serialize_minutes_delta",
    "اكتيبيم_موديلس_سيرياليز_يد_قائمة": "actipyme.models.serialize_id_list",
    "اكتيبيم_موديلس_عنصر_قائمة": "actipyme.models.ItemList",
    "اكتيبيم_موديلس_عنصر_قائمة_بروجيكت_ويث_الويد_اكتيونس": "actipyme.models.ItemList[ProjectWithAllowedActions]",
    "اكتيبيم_موديلس_عنصر_قائمة_تاسك_ويث_الويد_اكتيونس": "actipyme.models.ItemList[TaskWithAllowedActions]",
    "اكتيبيم_موديلس_عنصر_قائمة_ديبارتمينت": "actipyme.models.ItemList[Department]",
    "اكتيبيم_موديلس_عنصر_قائمة_كوستومير_ويث_الويد_اكتيون": "actipyme.models.ItemList[CustomerWithAllowedAction]",
    "اكتيبيم_موديلس_عنصر_قائمة_كومينت": "actipyme.models.ItemList[Comment]",
    "اكتيبيم_موديلس_عنصر_قائمة_ليف_نوع": "actipyme.models.ItemList[LeaveType]",
    "اكتيبيم_موديلس_عنصر_قائمة_نوع_من_ورك": "actipyme.models.ItemList[TypeOfWork]",
    "اكتيبيم_موديلس_عنصر_قائمة_وركفلو_ستاتوس": "actipyme.models.ItemList[WorkflowStatus]",
    "اكتيبيم_موديلس_عنصر_قائمة_وسير_ويث_الويد_اكتيونس": "actipyme.models.ItemList[UserWithAllowedActions]",
    "اكتيبيم_موديلس_عنصر_قائمة_وقت_زون_جمّع": "actipyme.models.ItemList[TimeZoneGroup]",
    "اكتيبيم_موديلس_فاليدات_تاريخ": "actipyme.models.validate_date",
    "اكتيبيم_موديلس_فاليدات_تاريخ_ووقت": "actipyme.models.validate_datetime",
    "اكتيبيم_موديلس_فاليدات_دقائق_فرق": "actipyme.models.validate_minutes_delta",
    "اكتيبيم_موديلس_فاليدات_يد_قائمة": "actipyme.models.validate_id_list",
    "اكتيبيم_موديلس_فورمات": "actipyme.models.Format",
    "اكتيبيم_موديلس_فيتوريس": "actipyme.models.Features",
    "اكتيبيم_موديلس_كلوك_فورمات": "actipyme.models.ClockFormat",
    "اكتيبيم_موديلس_كوستوم_اسم": "actipyme.models.CustomName",
    "اكتيبيم_موديلس_كوستوم_ناميس": "actipyme.models.CustomNames",
    "اكتيبيم_موديلس_كوستومير": "actipyme.models.Customer",
    "اكتيبيم_موديلس_كوستومير_قائمة": "actipyme.models.CustomerList",
    "اكتيبيم_موديلس_كوستومير_ويث_الويد_اكتيون": "actipyme.models.CustomerWithAllowedAction",
    "اكتيبيم_موديلس_كومباني": "actipyme.models.Company",
    "اكتيبيم_موديلس_كومينت": "actipyme.models.Comment",
    "اكتيبيم_موديلس_كومينت_قائمة": "actipyme.models.CommentList",
    "اكتيبيم_موديلس_ليف_نوع": "actipyme.models.LeaveType",
    "اكتيبيم_موديلس_ليف_نوع_بالانك": "actipyme.models.LeaveTypeBalance",
    "اكتيبيم_موديلس_ليف_نوع_قائمة": "actipyme.models.LeaveTypeList",
    "اكتيبيم_موديلس_ليف_وقت_ريكورد": "actipyme.models.LeaveTimeRecord",
    "اكتيبيم_موديلس_ليف_وقت_قائمة": "actipyme.models.LeaveTimeList",
    "اكتيبيم_موديلس_ليميتس": "actipyme.models.Limits",
    "اكتيبيم_موديلس_معلومات": "actipyme.models.Info",
    "اكتيبيم_موديلس_نوع_من_ورك": "actipyme.models.TypeOfWork",
    "اكتيبيم_موديلس_نوع_من_ورك_قائمة": "actipyme.models.TypeOfWorkList",
    "اكتيبيم_موديلس_وركفلو_ستاتوس": "actipyme.models.WorkflowStatus",
    "اكتيبيم_موديلس_وركفلو_ستاتوس_قائمة": "actipyme.models.WorkflowStatusList",
    "اكتيبيم_موديلس_وركفلو_ستاتوس_ويث_الويد_اكتيونس": "actipyme.models.WorkflowStatusWithAllowedActions",
    "اكتيبيم_موديلس_وركفلو_نوع_ينوم": "actipyme.models.WorkflowTypeEnum",
    "اكتيبيم_موديلس_ورلس": "actipyme.models.Urls",
    "اكتيبيم_موديلس_وسير": "actipyme.models.User",
    "اكتيبيم_موديلس_وسير_الويد_اكتيونس": "actipyme.models.UserAllowedActions",
    "اكتيبيم_موديلس_وسير_ستشيدول": "actipyme.models.UserSchedule",
    "اكتيبيم_موديلس_وسير_قائمة": "actipyme.models.UserList",
    "اكتيبيم_موديلس_وسير_ويث_الويد_اكتيونس": "actipyme.models.UserWithAllowedActions",
    "اكتيبيم_موديلس_وسير_يوم_TT_بيانات_ويث_يوم_وفسيت": "actipyme.models.UserDayTTDataWithDayOffset",
    "اكتيبيم_موديلس_وقت_تراك_ريكورد": "actipyme.models.TimeTrackRecord",
    "اكتيبيم_موديلس_وقت_تراك_قائمة": "actipyme.models.TimeTrackList",
    "اكتيبيم_موديلس_وقت_زون_جمّع": "actipyme.models.TimeZoneGroup",
    "اكتيبيم_موديلس_وقت_زون_جمّع_قائمة": "actipyme.models.TimeZoneGroupList",
    "اكتيبيم_موديلس_وقت_فورمات": "actipyme.models.TimeFormat",
    "اكتيبيم_موديلس_ويث_الويد_اكتيون": "actipyme.models.WithAllowedAction",
    "اكتيبيم_موديلس_ويث_ديتيلس": "actipyme.models.WithDetails",
    "اكتيبيم_موديلس_ويث_يد_موديل": "actipyme.models.WithIdModel",
    "اكتيبيم_موديلس_يفينت": "actipyme.models.Event",
    "اكتيبيم_موديلس_ينتيتي_صفّي_بين": "actipyme.models.EntityFilterBean",
}

ACTIPYME_CONSTS = {
}

IMPORT_MODULES = ['actipyme', 'actipyme.models']
IMPORT_CHECK = r"(?<![\w.])(?:actipyme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACTIPYME_HELP = [
    "# actipyme - مكتبة actipyme للغة APL",
]

_ACTIPYME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _actipyme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACTIPYME_CONSTS:
        return ACTIPYME_CONSTS[word]
    if word in ACTIPYME_FUNCS:
        return ACTIPYME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACTIPYME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACTIPYME_TOKEN.sub(_actipyme_replace, text)
