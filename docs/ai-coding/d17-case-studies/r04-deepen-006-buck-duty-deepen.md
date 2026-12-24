---
title: "Buck 轻载效率表查值与最小压差裕量主机模型"
description: "主机模型深化实测 buck-duty-deepen：电源 / Buck 效率；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-006-buck-duty.md"
case_env: "buck-duty-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: buck-duty-deepen
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck 轻载效率表查值与最小压差裕量主机模型

用「Buck 轻载效率表查值与最小压差裕量主机模型」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D17-deepen-006：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 场景锚点与输入事实：Buck 轻载效率表查值与最小压差裕…（D17-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电源 / Buck 效率（Buck 轻载效率表查值与最小压差裕量主机模型） · 记录 D17-deepen-006 |
| 主题焦点 | 主机模型深化实测 buck-duty-deepen：电源 / Buck 效率；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-006 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +12/-1 行（hunks=2），源码与测试合计 32 行 · 记录 D17-deepen-006 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-006 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-006 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-006 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-006 |

## 具体事实（10 项）（D17-deepen-006）

- **事实 1：** 实测对象：buck-duty-deepen「Buck 轻载效率表查值与最小压差裕量主机模型」，领域电源 / Buck 效率，记录 D17-deepen-006
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `buck-duty-deepen` 目录运行
- **事实 4：** diff 事实：+12/-1 行（hunks=2），涉及源码/测试共 32 行
- **事实 5：** 测试事实：修复前 0/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- **事实 6：** 耗时事实：修复前 53.3 ms，修复后 34.94 ms，合计 88.24 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 36 token、输出估算 136 token，折算 \$0.000174（示例单价口径）
- **事实 8：** 缺陷与修复：首版在轻载与重载都套用固定效率，且未检查最小压差裕量。修复：按负载百分比查效率表并插值，加入 Vout 必须低于 Vin−200 mV 的裕量校验。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- **事实 10：** 来源与复现：STM32G4 参考手册 RM0440 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/buck-duty-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：Buck 轻载效率表查值与最小压差裕…（D17-deepen-006）

把「Buck 轻载效率表查值与最小压差裕量主机模型」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

实施时先记录基线：运行 python3 test_impl.py 保存退出码、输出摘要与时间；再按单变量原则处理主机模型深化实测 buck-duty-deepen：电源 / Buck 效率；失败注入、边界…。若出现首版在轻载与重载都套用固定效率，且未检查最小压差裕量。，停止叠加补丁，回到最小复现并对照官方来源修正（buck-duty-deepen）。

记录 D17-deepen-006 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及主机模型深化实测 buck-duty-deepen：电源 / Buck 效率；失败注入、边界… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 buck-duty-deepen。

## 关键要点（8 条）（D17-deepen-006）

1. **范围与完成定义。** 在「Buck 轻载效率表查值与最小压差裕量主机模型」开始前固定范围：对象是电源 / Buck 效率（Buck 轻载效率表查值与最小压差裕量主机模型），验收以「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」为唯一完成定义，超出部分记录到后续清单。记录 D17-deepen-006 的对象为电源 / Buck 效率（Buck 轻载效率表查值与最小压差裕量主机模型），范围为电源 / Buck 效率的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与主机模型深化实测 buck-duty-deepen：电源 / Buck 效率；失败注入、边界… 直接相关的行号窗口。本页输入标识 buck-duty-deepen，来源锚点 STM32G4 参考手册 RM0440，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 把「Buck 轻载效率表查值与最小压差裕量主机模型」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D17-deepen-006：参数命令 `python3 test_impl.py`；diff +12/-1 行（hunks=2），源码与测试合计 32 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`python3 test_impl.py` 采集基线，修改后执行 `python3 test_impl.py` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）。步骤记录 D17-deepen-006：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 88.24 ms，diff +12/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-deepen-006）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 88.24 ms。
6. **失败模式与纠偏。** 「Buck 轻载效率表查值与最小压差裕量主机模型」的风险清单至少包含首版在轻载与重载都套用固定效率，且未检查最小压差裕量。；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）。反例记录（D17-deepen-006）：首版在轻载与重载都套用固定效率，且未检查最小压差裕量。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）。边界记录（D17-deepen-006）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 36 token、输出估算 136 token，按示例单价折算 \$0.000174（估算口径见页内）。
8. **归档复查与迁移。** 本页结论只适用于已核验的主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）。复查安排（D17-deepen-006）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）。

### 实测记录与可复现数据（D17-deepen-006）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | Buck 轻载效率表查值与最小压差裕量主机模型；电源 / Buck 效率；失败：首版在轻载与重载都套用固定效率，且未检查最小压差裕量。记录 D17-deepen-006 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-006） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-006） |
| 关键 diff 与改动行数 | 新增 12 行、删除 1 行（hunks=2）；变更前 2 行→变更后 13 行；涉及源码/测试合计 32 行（记录 D17-deepen-006） |
| 测试/编译结果 | 修复前 0/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-006） |
| 耗时（墙钟） | 修复前运行 53.3 ms；修复后运行 34.94 ms；合计 88.24 ms（本机实测，记录 D17-deepen-006） |
| Token/费用口径 | 输入估算 36 token、输出估算 136 token，按示例单价折算 \$0.000174；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-006） |
| 失败与修复过程 | 失败：首版在轻载与重载都套用固定效率，且未检查最小压差裕量。修复：按负载百分比查效率表并插值，加入 Vout 必须低于 Vin−200 mV 的裕量校验。（记录 D17-deepen-006） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-006） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/buck-duty-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-006） |

#### 控制台输出摘要（D17-deepen-006）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=(12000, 5000, 100) expected=463 got=416 / FAIL T02 args=(12000, 5000, 1000) expected=453 got=416 / FAIL T03 args=(5000, 4900, 500) expected='EXC:ValueError' got=980 / FAIL T04 args=(12000, 5000, 1100) expected='EXC:ValueError' got=416
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(12000, 5000, 1100) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=(0, 5000, 500) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(8000, 3300, 500) expected=434 got=434 / PASS 6/6
```

#### 关键 diff（D17-deepen-006）

```diff
--- before

+++ after

@@ -1,2 +1,13 @@

+EFF = [(0, 800), (100, 900), (500, 950), (1000, 920)]
 def run(vin_mv, vout_mv, load_permille):
-    return vout_mv * 1000 // vin_mv
+    if vin_mv <= 0 or vout_mv <= 0 or load_permille < 0 or load_permille > 1000:
+        raise ValueError("param")
+    if vout_mv > vin_mv - 200:
+        raise ValueError("margin")
+    eff = EFF[-1][1]
+    for (p0, e0), (p1, e1) in zip(EFF, EFF[1:]):
+        if p0 <= load_permille <= p1:
+            eff = int(e0 + (e1 - e0) * (load_permille - p0) / (p1 - p0))
+            break
+    den = vin_mv * eff
```

## 核对矩阵：Buck 轻载效率表查值与最小压差裕…（D17-deepen-006）

| 检查维度 | 「Buck 轻载效率表查值与最小压差裕量主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-006） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-006） |
| 风险样例 | 是否覆盖首版在轻载与重载都套用固定效率，且未检查最小压差裕量。| 反例、日志或测试用例 | 记录 D17-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-006 |

## 反模式提醒（D17-deepen-006）

1. **误区（D17-deepen-006）：** 在「Buck 轻载效率表查值与最小压差裕量主机模型」中把「主机模型深化实测 buck-duty-deepen：电源 / Buck 效率…」当口号，没有写成可执行验收标准（D17-deepen-006）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-006）：** 处理「Buck 轻载效率表查值与最小压差裕量主机模型」时忽略首版在轻载与重载都套用固定效率，且未检查最小压差裕量。的触发条件，只按顺利路径测试（D17-deepen-006）；**纠正：** 为 D17-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-006）：** 撰写「Buck 轻载效率表查值与最小压差裕量主机模型」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D17-deepen-006）；**纠正：** 回到 D17-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-006）：** 推进「Buck 轻载效率表查值与最小压差裕量主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-006）；**纠正：** 对 D17-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-006）：** 交付「Buck 轻载效率表查值与最小压差裕量主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-006）；**纠正：** 为 D17-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D17-deepen-006）

- [ ] 已写明「Buck 轻载效率表查值与最小压差裕量主机模型」的范围、禁止项与完成定义（D17-deepen-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +12/-1 行… 与电源 / Buck 效率（Buck 轻载效率表查值与最小压差… 实际版本一致（D17-deepen-006）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- [ ] 已为首版在轻载与重载都套用固定效率，且未检查最小压差裕量。准备失败注入或反例检查（D17-deepen-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）

## 延伸阅读（D17-deepen-006）

- 基础页：[r04-006-buck-duty.md](r04-006-buck-duty.md)
- 同模块关联：[r04-deepen-004-battery-ocv-deepen.md](r04-deepen-004-battery-ocv-deepen.md)
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）

## 来源与核验日期（D17-deepen-006）

以下来源用于「Buck 轻载效率表查值与最小压差裕量主机模型」口径核对（记录 D17-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-006）（补充：见「Buck 轻载效率表查值与最小压差裕量主机模型」）

---

**上一篇**：[电量计 SOC 积分限幅与容量百分比主机模型](./r04-deepen-005-coulomb-count-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r04-deepen-007-motor-ramp-deepen](./r04-deepen-007-motor-ramp-deepen.md)
