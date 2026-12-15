# 七年级下册页面（当前版）

线上：https://aka.doubaocdn.com/s/TDMSVFD0ib

## 结构

单页入口，不再需要四册门户页。

- 页头：七下封面 + 21 课时 / 3 单元 / 3 单元课件 / 5 件 3D 文物
- 单元导航：三列等宽（隋唐 / 辽宋夏金元 / 明清），点击到对应单元
- 单元表头：仅一个“单元课件 6 屏”入口（原重复的“单元总结”已删除）
- 课时卡：课号 + 课题 + 导入问题 + 关键词，21 张，指向 4 屏单课时

## 适配

1024 / 1366 / 1920 桌面、768 平板、390/430 手机均无横向溢出；≤1050px 封面图限高 250px，≤560px 限高 210px；≤640px 单元导航改三列纵向排布，课时卡单列。

## 链接

单元课件：隋唐 https://aka.doubaocdn.com/s/fdJKcuVr6f ｜ 辽宋夏金元 https://aka.doubaocdn.com/s/UrJ3BiGqkA ｜ 明清 https://aka.doubaocdn.com/s/kXdDhb60AI

课时 01–21：Bbdgg7EdvF、Z0yTdWFIKp、FIPGxOkfLh、TMQvcKDlHK、UHbi8QHwz4、fPIRZLVSkZ、Zv0IyNGiZe、2nhlv8c4cs、JuI8zY53QX、hjAIEP3OCE、KL4viIbst4、r5KgJxMSZT、flqPjcUKYI、4Ghud5kagw、Vat6BcK7m9、bVhKg9nX7v、gskCqydlEZ、oZJPzkU0SU、66YGOTGevd、u8J1ZUEcbP、SD1sER3Dos（前綴 https://aka.doubaocdn.com/s/）

## 源码

- l7x/out/七下_三单元21课.html（成品单文件）
- l7x/build_portal.py（七下段落生成逻辑）
- l7x/lessons/data.py、l7x/lessons/build.py（21 个单课时）
- l7x/unit1_v2.html、l7x/build_units.py（三份单元课件）
