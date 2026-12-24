---
title: "ADC 差分模式有符号换算与单端/差分配置主机模型"
description: "主机模型深化实测 adc-scale-deepen：ADC / 差分采样；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-001-adc-scale.md"
case_env: "adc-scale-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: adc-scale-deepen
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 差分模式有符号换算与单端/差分配置主机模型

围绕「ADC 差分模式有符号换算与单端/差分配置主机模型」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「主机模型深化实测 adc-scale-deepen：ADC / 差分采样；失败注入、边界/变异用例…」。本页记录 D17-deepen-001：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 本页信息卡：ADC 差分模式有符号换算与单端…（D17-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ADC / 差分采样（ADC 差分模式有符号换算与单端/差分配置主机模型） · 记录 D17-deepen-001 |
| 主题焦点 | 主机模型深化实测 adc-scale-deepen：ADC / 差分采样；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-001 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +13/-1 行（hunks=1），源码与测试合计 33 行 · 记录 D17-deepen-001 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-001 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-001 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-001 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-001 |

## 可核验事实清单（10 项）（D17-deepen-001）

- **事实 1：** 实测对象：adc-scale-deepen「ADC 差分模式有符号换算与单端/差分配置主机模型」，领域 ADC / 差分采样，记录 D17-deepen-001
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `adc-scale-deepen` 目录运行
- **事实 4：** diff 事实：+13/-1 行（hunks=1），涉及源码/测试共 33 行
- **事实 5：** 测试事实：修复前 1/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- **事实 6：** 耗时事实：修复前 37.34 ms，修复后 34.3 ms，合计 71.64 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 37 token、输出估算 112 token，折算 \$0.000145（示例单价口径）
- **事实 8：** 缺陷与修复：首版忽略 mode 开关，差分模式未减去中点偏移 2^(bits-1) 也未做负值符号处理。修复：区分 single 与 diff 模式：diff 先减去半量程偏移再按满量程缩放，校验 mode 与 raw 范围。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 ADC oneshot 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/adc-scale-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：ADC 差分模式有符号换算与单端…（D17-deepen-001）

「ADC 差分模式有符号换算与单端/差分配置主机模型」面向需要交付结果的读者：读完应能说清对象 ADC / 差分采样（ADC 差分模式有符号换算与单端/差分配置主机模型）、关键参数命令 `python3 test_impl.py`；diff +13/-1 行（hunks=1），源码与测试合计 33 行与如何证明结果正确。

团队复用时，把 adc-scale-deepen 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对首版忽略 mode 开关，差分模式未减去中点偏移 2^(bits-1) 也未做负值符号处理。、把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据与成本口径输入估算 37 token、输出估算 112 token，按示例单价折算 \$0.000145（估算口径见页内），避免同类问题在 ADC / 差分采样（ADC 差分模式有符号换算与单端/差分配置主机模型） 上重复出现。

若本页 adc-scale-deepen 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本/章节 → 用 python3 test_impl.py 构造最小回归断言。修复后在记录 D17-deepen-001 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D17-deepen-001）

1. **范围与完成定义。** 处理「ADC 差分模式有符号换算与单端/差分配置主机模型」时先把完成定义落成可执行条件：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；改动范围限定在 ADC / 差分采样的最小可复现主机模型实验与验收证据，不顺手重构无关模块。记录 D17-deepen-001 的对象为 ADC / 差分采样（ADC 差分模式有符号换算与单端/差分配置主机模型），范围为 ADC / 差分采样的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档的官方章节与本地命令输出放在同一证据目录，按 ADC / 差分采样（ADC 差分模式有符号换算与单端/差分配置主机模型） 的版本过滤；与主机模型深化实测 adc-scale-deepen：ADC / 差分采样；失败注入、边界… 无关的长日志先裁剪成带路径的索引。本页输入标识 adc-scale-deepen，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 事实层先锁定版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3），再引用环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 与命令 `python3 test_impl.py`；diff +13/-1 行（hunks=1），源码与测试合计 33 行；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D17-deepen-001：参数命令 `python3 test_impl.py`；diff +13/-1 行（hunks=1），源码与测试合计 33 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 执行按小步推进：先运行 `python3 test_impl.py` 记录基线，再实施与主机模型深化实测 adc-scale-deepen：ADC / 差分采样；失败注入、边界… 相关的最小改动，每步运行 `python3 test_impl.py` 并保存退出码、输出摘要与耗时。步骤记录 D17-deepen-001：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 71.64 ms，diff +13/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-deepen-001）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 71.64 ms。
6. **失败模式与纠偏。** 反例排查从把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）。反例记录（D17-deepen-001）：首版忽略 mode 开关，差分模式未减去中点偏移 2^(bits-1) 也未做负值符号处理。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）。
7. **权限数据与成本边界。** 数据侧注意：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）。边界记录（D17-deepen-001）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 37 token、输出估算 112 token，按示例单价折算 \$0.000145（估算口径见页内）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `python3 test_impl.py` 与关键边界样例，确认修复后 6/6 通过，耗时合计 71.64 ms，diff +13/-1 行未退化后再切换并保留回滚路径。复查安排（D17-deepen-001）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）。

### 实测记录与可复现数据（D17-deepen-001）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | ADC 差分模式有符号换算与单端/差分配置主机模型；ADC / 差分采样；失败：首版忽略 mode 开关，差分模式未减去中点偏移 2^(bits-1) 也未做负值符号处理。记录 D17-deepen-001 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-001） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-001） |
| 关键 diff 与改动行数 | 新增 13 行、删除 1 行（hunks=1）；变更前 2 行→变更后 14 行；涉及源码/测试合计 33 行（记录 D17-deepen-001） |
| 测试/编译结果 | 修复前 1/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-001） |
| 耗时（墙钟） | 修复前运行 37.34 ms；修复后运行 34.3 ms；合计 71.64 ms（本机实测，记录 D17-deepen-001） |
| Token/费用口径 | 输入估算 37 token、输出估算 112 token，按示例单价折算 \$0.000145；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-001） |
| 失败与修复过程 | 失败：首版忽略 mode 开关，差分模式未减去中点偏移 2^(bits-1) 也未做负值符号处理。修复：区分 single 与 diff 模式：diff 先减去半量程偏移再按满量程缩放，校验 mode 与 raw 范围。（记录 D17-deepen-001） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-001） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/adc-scale-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-001） |

#### 控制台输出摘要（D17-deepen-001）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(2048, 3300, 12, 'single') expected=1650 got=1650 / FAIL T02 args=(2048, 3300, 12, 'diff') expected=0 got=1650 / FAIL T03 args=(0, 3300, 12, 'diff') expected=-1650 got=0 / FAIL T04 args=(4096, 3300, 12, 'diff') expected='EXC:ValueError' got=3300
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(4096, 3300, 12, 'diff') expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=(10, 3300, 12, 'bad') expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(-1, 3300, 12, 'single') expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-deepen-001）

```diff
--- before

+++ after

@@ -1,2 +1,14 @@

 def run(raw, vref_mv, bits, mode):
-    return raw * vref_mv // ((1 << bits) - 1)
+    if mode not in ("single", "diff"):
+        raise ValueError("mode")
+    if bits not in (10, 12):
+        raise ValueError("bits")
+    if raw < 0 or raw >= (1 << bits):
+        raise ValueError("raw")
+    full = (1 << bits) - 1
+    if mode == "diff":
+        raw = raw - (1 << (bits - 1))
+    num = raw * vref_mv
+    if num >= 0:
```

## 检查维度对照：ADC 差分模式有符号换算与单端…（D17-deepen-001）

| 检查维度 | 「ADC 差分模式有符号换算与单端/差分配置主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-001） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-001） |
| 风险样例 | 是否覆盖首版忽略 mode 开关，差分模式未减去中点偏移 2^(bits-1… | 反例、日志或测试用例 | 记录 D17-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-001 |

## 失败样例（D17-deepen-001）

1. **误区（D17-deepen-001）：** 在「ADC 差分模式有符号换算与单端/差分配置主机模型」中把「主机模型深化实测 adc-scale-deepen：ADC / 差分采样…」当口号，没有写成可执行验收标准（D17-deepen-001）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-001）：** 处理「ADC 差分模式有符号换算与单端/差分配置主机模型」时忽略首版忽略 mode 开关，差分模式未减去中点偏移 2^… 的触发条件，只按顺利路径测试（D17-deepen-001）；**纠正：** 为 D17-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-001）：** 撰写「ADC 差分模式有符号换算与单端/差分配置主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D17-deepen-001）；**纠正：** 回到 D17-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-001）：** 推进「ADC 差分模式有符号换算与单端/差分配置主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-001）；**纠正：** 对 D17-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-001）：** 交付「ADC 差分模式有符号换算与单端/差分配置主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-001）；**纠正：** 为 D17-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D17-deepen-001）

- [ ] 已写明「ADC 差分模式有符号换算与单端/差分配置主机模型」的范围、禁止项与完成定义（D17-deepen-001）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-001）（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +13/-1 行… 与 ADC / 差分采样（ADC 差分模式有符号换算与单端… 实际版本一致（D17-deepen-001）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-001）（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- [ ] 已为首版忽略 mode 开关，差分模式未减去中点偏移 2^… 准备失败注入或反例检查（D17-deepen-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-001）（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-001）（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-001）（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）

## 深化与延伸（D17-deepen-001）

- 基础页：[r04-001-adc-scale.md](r04-001-adc-scale.md)
- 同模块关联：[r04-deepen-010-bms-balance-deepen.md](r04-deepen-010-bms-balance-deepen.md)
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）

## 来源与核验日期（D17-deepen-001）

以下来源用于「ADC 差分模式有符号换算与单端/差分配置主机模型」口径核对（记录 D17-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-001）（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-001）（补充：见「ADC 差分模式有符号换算与单端/差分配置主机模型」）

---

**上一篇**：[多路电源上电时序与间隔校验主机模型](./r04-013-power-seq.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 中值滤波窗口校验与尖峰抑制主机模型](./r04-deepen-002-adc-filter-deepen.md)
