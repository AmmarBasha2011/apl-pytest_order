"""مولّد تلقائياً — مكتبة pytest_order لـ APL.

مكتبة pytest_order للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_order، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_ORDER_FUNCS = {
    "بيتيست_وردير_بلوجين_بيتيست_ادوبتيون": "pytest_order.plugin.pytest_addoption",
    "بيتيست_وردير_بلوجين_بيتيست_جينيرات_تيستس": "pytest_order.plugin.pytest_generate_tests",
    "بيتيست_وردير_بلوجين_بيتيست_كونفيجور": "pytest_order.plugin.pytest_configure",
    "بيتيست_وردير_بلوجين_موديفي_عناصر": "pytest_order.plugin.modify_items",
    "بيتيست_وردير_بلوجين_موديفي_عناصر_جين": "pytest_order.plugin.modify_items_gen",
    "بيتيست_وردير_بلوجين_ورديرينج_بلوجين": "pytest_order.plugin.OrderingPlugin",
    "بيتيست_وردير_سورتير_جمّع_سورتير": "pytest_order.sorter.GroupSorter",
    "بيتيست_وردير_سورتير_جمّع_سورتير_جمّع_فور_عنصر": "pytest_order.sorter.GroupSorter.group_for_item",
    "بيتيست_وردير_سورتير_جمّع_سورتير_رتّب_حسب_ترتيبي_ماركيرس": "pytest_order.sorter.GroupSorter.sort_by_ordinal_markers",
    "بيتيست_وردير_سورتير_جمّع_سورتير_كوليكت_جمّع_ماركس": "pytest_order.sorter.GroupSorter.collect_group_marks",
    "بيتيست_وردير_سورتير_جمّع_سورتير_مرتب_جراوبس": "pytest_order.sorter.GroupSorter.sorted_groups",
    "بيتيست_وردير_سورتير_جمّع_سورتير_هاندل_ريل_ماركس": "pytest_order.sorter.GroupSorter.handle_rel_marks",
    "بيتيست_وردير_سورتير_ديريكتوري_عنصر_جراوبس": "pytest_order.sorter.directory_item_groups",
    "بيتيست_وردير_سورتير_سكوب_سورتير": "pytest_order.sorter.ScopeSorter",
    "بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_عناصر": "pytest_order.sorter.ScopeSorter.sort_items",
    "بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_عناصر_ين_سكوب": "pytest_order.sorter.ScopeSorter.sort_items_in_scope",
    "بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_كلاس_جراوبس": "pytest_order.sorter.ScopeSorter.sort_class_groups",
    "بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_ين_سيسيون_سكوب": "pytest_order.sorter.ScopeSorter.sort_in_session_scope",
    "بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_ين_مودول_سكوب": "pytest_order.sorter.ScopeSorter.sort_in_module_scope",
    "بيتيست_وردير_سورتير_سكوب_فروم_اسم": "pytest_order.sorter.scope_from_name",
    "بيتيست_وردير_سورتير_سكوبيد_نود_يد": "pytest_order.sorter.scoped_node_id",
    "بيتيست_وردير_سورتير_سورتير": "pytest_order.sorter.Sorter",
    "بيتيست_وردير_سورتير_سورتير_رتّب_عناصر": "pytest_order.sorter.Sorter.sort_items",
    "بيتيست_وردير_سورتير_سورتير_ريسولف_ديبيندينسي_ماركيرس": "pytest_order.sorter.Sorter.resolve_dependency_markers",
    "بيتيست_وردير_سورتير_سورتير_عناصر_فروم_كلاس_لابيل": "pytest_order.sorter.Sorter.items_from_class_label",
    "بيتيست_وردير_سورتير_سورتير_عناصر_فروم_لابيل": "pytest_order.sorter.Sorter.items_from_label",
    "بيتيست_وردير_سورتير_سورتير_كوليكت_ماركيرس": "pytest_order.sorter.Sorter.collect_markers",
    "بيتيست_وردير_سورتير_سورتير_ماتشينج_الياس": "pytest_order.sorter.Sorter.matching_alias",
    "بيتيست_وردير_سورتير_سورتير_مارك_بينينج": "pytest_order.sorter.Sorter.mark_binning",
    "بيتيست_وردير_سورتير_سورتير_هاندل_ديبيندينسي_مارك": "pytest_order.sorter.Sorter.handle_dependency_mark",
    "بيتيست_وردير_سورتير_سورتير_هاندل_ريلاتيف_ماركس": "pytest_order.sorter.Sorter.handle_relative_marks",
    "بيتيست_وردير_سورتير_سورتير_هاندل_قبل_ور_بعد_مارك": "pytest_order.sorter.Sorter.handle_before_or_after_mark",
    "بيتيست_وردير_سورتير_سورتير_هاندل_وردير_مارك": "pytest_order.sorter.Sorter.handle_order_mark",
    "بيتيست_وردير_سورتير_سورتير_هاندل_وردير_ماركس": "pytest_order.sorter.Sorter.handle_order_marks",
    "بيتيست_وردير_سورتير_سورتير_وارن_اباوت_ونكنون_تيست": "pytest_order.sorter.Sorter.warn_about_unknown_test",
    "بيتيست_وردير_سورتير_كلاس_عنصر_جراوبس": "pytest_order.sorter.class_item_groups",
    "بيتيست_وردير_سورتير_مودول_عنصر_جراوبس": "pytest_order.sorter.module_item_groups",
    "بيتيست_وردير_سيتينجس_سكوب": "pytest_order.settings.Scope",
    "بيتيست_وردير_سيتينجس_سيتينجس": "pytest_order.settings.Settings",
    "بيتيست_وردير_عنصر_ريلاتيف_مارك": "pytest_order.item.RelativeMark",
    "بيتيست_وردير_عنصر_صفّي_ماركس": "pytest_order.item.filter_marks",
    "بيتيست_وردير_عنصر_عنصر": "pytest_order.item.Item",
    "بيتيست_وردير_عنصر_عنصر_بارينت_مسار": "pytest_order.item.Item.parent_path",
    "بيتيست_وردير_عنصر_عنصر_جمّع": "pytest_order.item.ItemGroup",
    "بيتيست_وردير_عنصر_عنصر_جمّع_ديك_ريل_ماركس": "pytest_order.item.ItemGroup.dec_rel_marks",
    "بيتيست_وردير_عنصر_عنصر_جمّع_مدّد": "pytest_order.item.ItemGroup.extend",
    "بيتيست_وردير_عنصر_عنصر_جمّع_ينك_ريل_ماركس": "pytest_order.item.ItemGroup.inc_rel_marks",
    "بيتيست_وردير_عنصر_عنصر_ديك_ريل_ماركس": "pytest_order.item.Item.dec_rel_marks",
    "بيتيست_وردير_عنصر_عنصر_قائمة": "pytest_order.item.ItemList",
    "بيتيست_وردير_عنصر_عنصر_قائمة_ابلي_ريلاتيف_كونسترينتس": "pytest_order.item.ItemList.apply_relative_constraints",
    "بيتيست_وردير_عنصر_عنصر_قائمة_برينت_ونهاندليد_عناصر": "pytest_order.item.ItemList.print_unhandled_items",
    "بيتيست_وردير_عنصر_عنصر_قائمة_جمّع_وردير": "pytest_order.item.ItemList.group_order",
    "بيتيست_وردير_عنصر_عنصر_قائمة_رتّب_نومبيريد_عناصر": "pytest_order.item.ItemList.sort_numbered_items",
    "بيتيست_وردير_عنصر_عنصر_قائمة_رقم_من_ريل_جراوبس": "pytest_order.item.ItemList.number_of_rel_groups",
    "بيتيست_وردير_عنصر_عنصر_قائمة_كوليكت_ماركيرس": "pytest_order.item.ItemList.collect_markers",
    "بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_ديب_ماركس": "pytest_order.item.ItemList.handle_dep_marks",
    "بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_ريل_ماركس": "pytest_order.item.ItemList.handle_rel_marks",
    "بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_ريلاتيف_ماركس": "pytest_order.item.ItemList.handle_relative_marks",
    "بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_وردير_مارك": "pytest_order.item.ItemList.handle_order_mark",
    "بيتيست_وردير_عنصر_عنصر_ينك_ريل_ماركس": "pytest_order.item.Item.inc_rel_marks",
    "بيتيست_وردير_عنصر_موف_عنصر": "pytest_order.item.move_item",
}

PYTEST_ORDER_CONSTS = {
}

IMPORT_MODULES = ['pytest_order', 'pytest_order.item', 'pytest_order.plugin', 'pytest_order.settings', 'pytest_order.sorter']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_order)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_ORDER_HELP = [
    "# pytest_order - مكتبة pytest_order للغة APL",
]

_PYTEST_ORDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_order_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_ORDER_CONSTS:
        return PYTEST_ORDER_CONSTS[word]
    if word in PYTEST_ORDER_FUNCS:
        return PYTEST_ORDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_ORDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_ORDER_TOKEN.sub(_pytest_order_replace, text)
