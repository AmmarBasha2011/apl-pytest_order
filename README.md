# مكتبة pytest_order للغة APL

مكتبة pytest_order للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_order`.

## التثبيت

```
عمار مكتبة تحميل pytest_order
```

أو من داخل مشروعك:

```apl
استورد pytest_order
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_order`، فلازم تكون متسطبة:

```
pip install pytest-order
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 61، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_وردير_بلوجين_بيتيست_ادوبتيون` | `pytest_order.plugin.pytest_addoption` | دالة |
| `بيتيست_وردير_بلوجين_بيتيست_جينيرات_تيستس` | `pytest_order.plugin.pytest_generate_tests` | دالة |
| `بيتيست_وردير_بلوجين_بيتيست_كونفيجور` | `pytest_order.plugin.pytest_configure` | دالة |
| `بيتيست_وردير_بلوجين_موديفي_عناصر` | `pytest_order.plugin.modify_items` | دالة |
| `بيتيست_وردير_بلوجين_موديفي_عناصر_جين` | `pytest_order.plugin.modify_items_gen` | دالة |
| `بيتيست_وردير_بلوجين_ورديرينج_بلوجين` | `pytest_order.plugin.OrderingPlugin` | دالة |
| `بيتيست_وردير_سورتير_جمّع_سورتير` | `pytest_order.sorter.GroupSorter` | دالة |
| `بيتيست_وردير_سورتير_جمّع_سورتير_جمّع_فور_عنصر` | `pytest_order.sorter.GroupSorter.group_for_item` | دالة |
| `بيتيست_وردير_سورتير_جمّع_سورتير_رتّب_حسب_ترتيبي_ماركيرس` | `pytest_order.sorter.GroupSorter.sort_by_ordinal_markers` | دالة |
| `بيتيست_وردير_سورتير_جمّع_سورتير_كوليكت_جمّع_ماركس` | `pytest_order.sorter.GroupSorter.collect_group_marks` | دالة |
| `بيتيست_وردير_سورتير_جمّع_سورتير_مرتب_جراوبس` | `pytest_order.sorter.GroupSorter.sorted_groups` | دالة |
| `بيتيست_وردير_سورتير_جمّع_سورتير_هاندل_ريل_ماركس` | `pytest_order.sorter.GroupSorter.handle_rel_marks` | دالة |
| `بيتيست_وردير_سورتير_ديريكتوري_عنصر_جراوبس` | `pytest_order.sorter.directory_item_groups` | دالة |
| `بيتيست_وردير_سورتير_سكوب_سورتير` | `pytest_order.sorter.ScopeSorter` | دالة |
| `بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_عناصر` | `pytest_order.sorter.ScopeSorter.sort_items` | دالة |
| `بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_عناصر_ين_سكوب` | `pytest_order.sorter.ScopeSorter.sort_items_in_scope` | دالة |
| `بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_كلاس_جراوبس` | `pytest_order.sorter.ScopeSorter.sort_class_groups` | دالة |
| `بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_ين_سيسيون_سكوب` | `pytest_order.sorter.ScopeSorter.sort_in_session_scope` | دالة |
| `بيتيست_وردير_سورتير_سكوب_سورتير_رتّب_ين_مودول_سكوب` | `pytest_order.sorter.ScopeSorter.sort_in_module_scope` | دالة |
| `بيتيست_وردير_سورتير_سكوب_فروم_اسم` | `pytest_order.sorter.scope_from_name` | دالة |
| `بيتيست_وردير_سورتير_سكوبيد_نود_يد` | `pytest_order.sorter.scoped_node_id` | دالة |
| `بيتيست_وردير_سورتير_سورتير` | `pytest_order.sorter.Sorter` | دالة |
| `بيتيست_وردير_سورتير_سورتير_رتّب_عناصر` | `pytest_order.sorter.Sorter.sort_items` | دالة |
| `بيتيست_وردير_سورتير_سورتير_ريسولف_ديبيندينسي_ماركيرس` | `pytest_order.sorter.Sorter.resolve_dependency_markers` | دالة |
| `بيتيست_وردير_سورتير_سورتير_عناصر_فروم_كلاس_لابيل` | `pytest_order.sorter.Sorter.items_from_class_label` | دالة |
| `بيتيست_وردير_سورتير_سورتير_عناصر_فروم_لابيل` | `pytest_order.sorter.Sorter.items_from_label` | دالة |
| `بيتيست_وردير_سورتير_سورتير_كوليكت_ماركيرس` | `pytest_order.sorter.Sorter.collect_markers` | دالة |
| `بيتيست_وردير_سورتير_سورتير_ماتشينج_الياس` | `pytest_order.sorter.Sorter.matching_alias` | دالة |
| `بيتيست_وردير_سورتير_سورتير_مارك_بينينج` | `pytest_order.sorter.Sorter.mark_binning` | دالة |
| `بيتيست_وردير_سورتير_سورتير_هاندل_ديبيندينسي_مارك` | `pytest_order.sorter.Sorter.handle_dependency_mark` | دالة |
| `بيتيست_وردير_سورتير_سورتير_هاندل_ريلاتيف_ماركس` | `pytest_order.sorter.Sorter.handle_relative_marks` | دالة |
| `بيتيست_وردير_سورتير_سورتير_هاندل_قبل_ور_بعد_مارك` | `pytest_order.sorter.Sorter.handle_before_or_after_mark` | دالة |
| `بيتيست_وردير_سورتير_سورتير_هاندل_وردير_مارك` | `pytest_order.sorter.Sorter.handle_order_mark` | دالة |
| `بيتيست_وردير_سورتير_سورتير_هاندل_وردير_ماركس` | `pytest_order.sorter.Sorter.handle_order_marks` | دالة |
| `بيتيست_وردير_سورتير_سورتير_وارن_اباوت_ونكنون_تيست` | `pytest_order.sorter.Sorter.warn_about_unknown_test` | دالة |
| `بيتيست_وردير_سورتير_كلاس_عنصر_جراوبس` | `pytest_order.sorter.class_item_groups` | دالة |
| `بيتيست_وردير_سورتير_مودول_عنصر_جراوبس` | `pytest_order.sorter.module_item_groups` | دالة |
| `بيتيست_وردير_سيتينجس_سكوب` | `pytest_order.settings.Scope` | دالة |
| `بيتيست_وردير_سيتينجس_سيتينجس` | `pytest_order.settings.Settings` | دالة |
| `بيتيست_وردير_عنصر_ريلاتيف_مارك` | `pytest_order.item.RelativeMark` | دالة |
| `بيتيست_وردير_عنصر_صفّي_ماركس` | `pytest_order.item.filter_marks` | دالة |
| `بيتيست_وردير_عنصر_عنصر` | `pytest_order.item.Item` | دالة |
| `بيتيست_وردير_عنصر_عنصر_بارينت_مسار` | `pytest_order.item.Item.parent_path` | دالة |
| `بيتيست_وردير_عنصر_عنصر_جمّع` | `pytest_order.item.ItemGroup` | دالة |
| `بيتيست_وردير_عنصر_عنصر_جمّع_ديك_ريل_ماركس` | `pytest_order.item.ItemGroup.dec_rel_marks` | دالة |
| `بيتيست_وردير_عنصر_عنصر_جمّع_مدّد` | `pytest_order.item.ItemGroup.extend` | دالة |
| `بيتيست_وردير_عنصر_عنصر_جمّع_ينك_ريل_ماركس` | `pytest_order.item.ItemGroup.inc_rel_marks` | دالة |
| `بيتيست_وردير_عنصر_عنصر_ديك_ريل_ماركس` | `pytest_order.item.Item.dec_rel_marks` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة` | `pytest_order.item.ItemList` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_ابلي_ريلاتيف_كونسترينتس` | `pytest_order.item.ItemList.apply_relative_constraints` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_برينت_ونهاندليد_عناصر` | `pytest_order.item.ItemList.print_unhandled_items` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_جمّع_وردير` | `pytest_order.item.ItemList.group_order` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_رتّب_نومبيريد_عناصر` | `pytest_order.item.ItemList.sort_numbered_items` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_رقم_من_ريل_جراوبس` | `pytest_order.item.ItemList.number_of_rel_groups` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_كوليكت_ماركيرس` | `pytest_order.item.ItemList.collect_markers` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_ديب_ماركس` | `pytest_order.item.ItemList.handle_dep_marks` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_ريل_ماركس` | `pytest_order.item.ItemList.handle_rel_marks` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_ريلاتيف_ماركس` | `pytest_order.item.ItemList.handle_relative_marks` | دالة |
| `بيتيست_وردير_عنصر_عنصر_قائمة_هاندل_وردير_مارك` | `pytest_order.item.ItemList.handle_order_mark` | دالة |
| `بيتيست_وردير_عنصر_عنصر_ينك_ريل_ماركس` | `pytest_order.item.Item.inc_rel_marks` | دالة |
| `بيتيست_وردير_عنصر_موف_عنصر` | `pytest_order.item.move_item` | دالة |
