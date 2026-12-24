---
title: "电池 OCV 温度修正与查表边界主机模型"
description: "主机模型深化实测 battery-ocv-deepen：电池 / SOC 温度修正；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-004-battery-ocv.md"
case_env: "battery-ocv-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: battery-ocv-deepen
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电池 OCV 温度修正与查表边界主机模型

「电池 OCV 温度修正与查表边界主机模型」的讨论对象是电池 / SOC 温度修正（电池 OCV 温度修正与查表边界主机模型），验收锚点为 `python3 test_impl.py`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D17-deepen-004：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 本页信息卡：电池 OCV 温度修正与查表边界主机…（D17-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电池 / SOC 温度修正（电池 OCV 温度修正与查表边界主机模型） · 记录 D17-deepen-004 |
| 主题焦点 | 主机模型深化实测 battery-ocv-deepen：电池 / SOC 温度修正；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-004 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +9/-3 行（hunks=2），源码与测试合计 31 行 · 记录 D17-deepen-004 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-004 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-004 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-004 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-004 |

## 可核验事实清单（10 项）（D17-deepen-004）

- **事实 1：** 实测对象：battery-ocv-deepen「电池 OCV 温度修正与查表边界主机模型」，领域电池 / SOC 温度修正，记录 D17-deepen-004
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `battery-ocv-deepen` 目录运行
- **事实 4：** diff 事实：+9/-3 行（hunks=2），涉及源码/测试共 31 行
- **事实 5：** 测试事实：修复前 2/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- **事实 6：** 耗时事实：修复前 51.16 ms，修复后 39.4 ms，合计 90.56 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 82 token、输出估算 130 token，折算 \$0.000181（示例单价口径）
- **事实 8：** 缺陷与修复：首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。修复：按温度分段给 OCV 查表加偏移（<10°C −20 mV、10–35°C 0、>35°C +10 mV），校验温度 -20..60。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 ADC oneshot 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/battery-ocv-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：电池 OCV 温度修正与查表边界主机…（D17-deepen-004）

用「电池 OCV 温度修正与查表边界主机模型」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

从风险控制看，首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。必须前置检查；同时要防止把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「电池 OCV 温度修正与查表边界主机模型」）。建议把两项写成失败注入或反例，并在 python3 test_impl.py 的复验记录中附上原始输出与结论（D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）。

若本页 battery-ocv-deepen 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本/章节 → 用 python3 test_impl.py 构造最小回归断言。修复后在记录 D17-deepen-004 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D17-deepen-004）

1. **范围与完成定义。** 在「电池 OCV 温度修正与查表边界主机模型」开始前固定范围：对象是电池 / SOC 温度修正（电池 OCV 温度修正与查表边界主机模型），验收以「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」为唯一完成定义，超出部分记录到后续清单。记录 D17-deepen-004 的对象为电池 / SOC 温度修正（电池 OCV 温度修正与查表边界主机模型），范围为电池 / SOC 温度修正的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档的官方章节与本地命令输出放在同一证据目录，按电池 / SOC 温度修正（电池 OCV 温度修正与查表边界主机模型） 的版本过滤；与主机模型深化实测 battery-ocv-deepen：电池 / SOC 温度修正；失败注入… 无关的长日志先裁剪成带路径的索引。本页输入标识 battery-ocv-deepen，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 事实层先锁定版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3），再引用环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 与命令 `python3 test_impl.py`；diff +9/-3 行（hunks=2），源码与测试合计 31 行；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D17-deepen-004：参数命令 `python3 test_impl.py`；diff +9/-3 行（hunks=2），源码与测试合计 31 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 落地「电池 OCV 温度修正与查表边界主机模型」的步骤是预检 → 最小改动 → `python3 test_impl.py` 验证 → 归档证据；`python3 test_impl.py` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D17-deepen-004：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 「电池 OCV 温度修正与查表边界主机模型」的通过标准不是“能跑”，而是修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D17-deepen-004）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 90.56 ms。
6. **失败模式与纠偏。** 反例排查从把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本（补充：见「电池 OCV 温度修正与查表边界主机模型」）。反例记录（D17-deepen-004）：首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「电池 OCV 温度修正与查表边界主机模型」）。
7. **权限数据与成本边界。** 成本口径按输入估算 82 token、输出估算 130 token，按示例单价折算 \$0.000181（估算口径见页内） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试。边界记录（D17-deepen-004）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 82 token、输出估算 130 token，按示例单价折算 \$0.000181（估算口径见页内）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `python3 test_impl.py` 与关键边界样例，确认修复后 6/6 通过，耗时合计 90.56 ms，diff +9/-3 行未退化后再切换并保留回滚路径。复查安排（D17-deepen-004）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「电池 OCV 温度修正与查表边界主机模型」）。

### 实测记录与可复现数据（D17-deepen-004）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 电池 OCV 温度修正与查表边界主机模型；电池 / SOC 温度修正；失败：首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。记录 D17-deepen-004 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-004） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-004） |
| 关键 diff 与改动行数 | 新增 9 行、删除 3 行（hunks=2）；变更前 6 行→变更后 12 行；涉及源码/测试合计 31 行（记录 D17-deepen-004） |
| 测试/编译结果 | 修复前 2/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-004） |
| 耗时（墙钟） | 修复前运行 51.16 ms；修复后运行 39.4 ms；合计 90.56 ms（本机实测，记录 D17-deepen-004） |
| Token/费用口径 | 输入估算 82 token、输出估算 130 token，按示例单价折算 \$0.000181；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-004） |
| 失败与修复过程 | 失败：首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。修复：按温度分段给 OCV 查表加偏移（<10°C −20 mV、10–35°C 0、>35°C +10 mV），校验温度 -20..60。（记录 D17-deepen-004） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-004） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/battery-ocv-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-004） |

#### 控制台输出摘要（D17-deepen-004）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(3750, 25) expected=40 got=40 / FAIL T02 args=(3770, 0) expected=48 got=44 / FAIL T03 args=(3790, 40) expected=46 got=48 / PASS T04 args=(3250, 0) expected=5 got=5
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(3250, 0) expected=5 got=5 / PASS T05 args=(2960, 0) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(3750, 70) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-deepen-004）

```diff
--- before

+++ after

@@ -2,5 +2,11 @@

 def run(mv, temp_c):
+    if temp_c < -20 or temp_c > 60:
+        raise ValueError("temp")
+    adj = -20 if temp_c < 10 else (10 if temp_c > 35 else 0)
+    v = mv - adj
+    if v < 3000 or v > 4200:
+        raise ValueError("mv")
     for (x0, y0), (x1, y1) in zip(TABLE, TABLE[1:]):
-        if x0 <= mv <= x1:
-            return y0 + (y1 - y0) * (mv - x0) // (x1 - x0)
-    return 0
+        if x0 <= v <= x1:
+            return int((y0 * (x1 - x0) + (y1 - y0) * (v - x0) + (x1 - x0) // 2) // (x1 - x0))
```

## 检查维度对照：电池 OCV 温度修正与查表边界主机…（D17-deepen-004）

| 检查维度 | 「电池 OCV 温度修正与查表边界主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-004） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-004） |
| 风险样例 | 是否覆盖首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。| 反例、日志或测试用例 | 记录 D17-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-004 |

## 误区与纠正（D17-deepen-004）

1. **误区（D17-deepen-004）：** 在「电池 OCV 温度修正与查表边界主机模型」中把「主机模型深化实测 battery-ocv-deepen：电池 / SOC…」当口号，没有写成可执行验收标准（D17-deepen-004）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-004）：** 处理「电池 OCV 温度修正与查表边界主机模型」时忽略首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。的触发条件，只按顺利路径测试（D17-deepen-004）；**纠正：** 为 D17-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-004）：** 撰写「电池 OCV 温度修正与查表边界主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D17-deepen-004）；**纠正：** 回到 D17-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-004）：** 推进「电池 OCV 温度修正与查表边界主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-004）；**纠正：** 对 D17-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-004）：** 交付「电池 OCV 温度修正与查表边界主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-004）；**纠正：** 为 D17-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D17-deepen-004）

- [ ] 已写明「电池 OCV 温度修正与查表边界主机模型」的范围、禁止项与完成定义（D17-deepen-004）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +9/-3 行… 与电池 / SOC 温度修正（电池 OCV… 实际版本一致（D17-deepen-004）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- [ ] 已为首版未考虑低温容量偏移与温度补偿，且在表端点外静默截断。准备失败注入或反例检查（D17-deepen-004）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）

## 深化与延伸（D17-deepen-004）

- 基础页：[r04-004-battery-ocv.md](r04-004-battery-ocv.md)
- 同模块关联：[r04-deepen-009-crc8-frame-deepen.md](r04-deepen-009-crc8-frame-deepen.md)（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「电池 OCV 温度修正与查表边界主机模型」）

## 来源与核验日期（D17-deepen-004）

以下来源用于「电池 OCV 温度修正与查表边界主机模型」口径核对（记录 D17-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-004）（补充：见「电池 OCV 温度修正与查表边界主机模型」）

---

**上一篇**：[PWM 互补死区时间与有效占空比计算主机模型](./r04-deepen-003-pwm-deadtime-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电量计 SOC 积分限幅与容量百分比主机模型](./r04-deepen-005-coulomb-count-deepen.md)
