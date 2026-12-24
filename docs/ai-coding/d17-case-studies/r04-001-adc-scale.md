---
title: "ADC 原始码到毫伏换算与量程校验主机模型"
description: "主机模型实测案例 adc-scale：ADC / 采样换算；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "adc-scale · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: adc-scale
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 原始码到毫伏换算与量程校验主机模型

「ADC 原始码到毫伏换算与量程校验主机模型」不假设读者已记住手册细节，因此把对象 ADC / 采样换算（ADC 原始码到毫伏换算与量程校验主机模型） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D17-new-001：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 工程锚点表：ADC 原始码到毫伏换算与量程校验主…（D17-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ADC / 采样换算（ADC 原始码到毫伏换算与量程校验主机模型） · 记录 D17-new-001 |
| 主题焦点 | 主机模型实测案例 adc-scale：ADC / 采样换算；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-001 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +7/-1 行（hunks=1），源码与测试合计 27 行 · 记录 D17-new-001 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-001 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-001 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-001 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-001 |

## 核验事实列表（D17-new-001）

- **事实 1：** 实测对象：adc-scale「ADC 原始码到毫伏换算与量程校验主机模型」，领域 ADC / 采样换算，记录 D17-new-001
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `adc-scale` 目录运行（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- **事实 4：** diff 事实：+7/-1 行（hunks=1），涉及源码/测试共 27 行（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- **事实 5：** 测试事实：修复前 3/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- **事实 6：** 耗时事实：修复前 45.32 ms，修复后 34.44 ms，合计 79.76 ms（本机墙钟）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- **事实 7：** 费用口径：输入估算 34 token、输出估算 73 token，折算 \$9.8e-05（示例单价口径）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- **事实 8：** 缺陷与修复：首版未校验原始码范围与分辨率，且用 2^bits 做除数导致满量程偏小、截断误差（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。修复：补上 bits∈{10,12} 与 raw 范围校验，按 (raw×Vref)/(2^bits−1) 四舍五入（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 ADC oneshot 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/adc-scale`，核验日期 2026-12-16（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）

## 场景拆解与适用边界：ADC 原始码到毫伏换算与量程校验主…（D17-new-001）

本页从工程落地角度拆解「ADC 原始码到毫伏换算与量程校验主机模型」，把「主机模型实测案例 adc-scale：ADC / 采样换算；任务书、环境、命令、diff…」转成可执行的输入、动作、产物与证据，覆盖 ADC / 采样换算（ADC 原始码到毫伏换算与量程校验主机模型）。

从风险控制看，首版未校验原始码范围与分辨率，且用 2^bits 做除数导致满量程偏小、截断误差。必须前置检查；同时要防止把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。建议把两项写成失败注入或反例，并在 python3 test_impl.py 的复验记录中附上原始输出与结论（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。

对 adc-scale 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档的版本更新与条款变化，定期检查首版未校验原始码范围与分辨率，且用 2^bits 做除数导致满量程偏小、截断误差。相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。

## 交付要点（8 条）（D17-new-001）

1. **范围与完成定义。** 「ADC 原始码到毫伏换算与量程校验主机模型」的第一项约束是写清目标与禁止项：只围绕主机模型实测案例 adc-scale：ADC / 采样换算；任务书、环境、命令、diff… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D17-new-001 的对象为 ADC / 采样换算（ADC 原始码到毫伏换算与量程校验主机模型），范围为 ADC / 采样换算的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档的官方章节与本地命令输出放在同一证据目录，按 ADC / 采样换算（ADC 原始码到毫伏换算与量程校验主机模型） 的版本过滤；与主机模型实测案例 adc-scale：ADC / 采样换算；任务书、环境、命令、diff… 无关的长日志先裁剪成带路径的索引（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。本页输入标识 adc-scale，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：命令 `python3 test_impl.py`；diff +7/-1 行（hunks=1），源码与测试合计 27 行；寄存器/配置项按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。核验口径 D17-new-001：参数命令 `python3 test_impl.py`；diff +7/-1 行（hunks=1），源码与测试合计 27 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 执行按小步推进：先运行 `python3 test_impl.py` 记录基线，再实施与主机模型实测案例 adc-scale：ADC / 采样换算；任务书、环境、命令、diff… 相关的最小改动，每步运行 `python3 test_impl.py` 并保存退出码、输出摘要与耗时。步骤记录 D17-new-001：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 79.76 ms，diff +7/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-new-001）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 79.76 ms（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。
6. **失败模式与纠偏。** 重点检查首版未校验原始码范围与分辨率，且用 2^bits 做除数导致满量程偏小、截断误差。与把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。反例记录（D17-new-001）：首版未校验原始码范围与分辨率，且用 2^bits 做除数导致满量程偏小、截断误差（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。边界记录（D17-new-001）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 34 token、输出估算 73 token，按示例单价折算 \$9.8e-05（估算口径见页内）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。复查安排（D17-new-001）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）。

### 实测记录与可复现数据（D17-new-001）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | ADC 原始码到毫伏换算与量程校验主机模型；ADC / 采样换算；失败：首版未校验原始码范围与分辨率，且用 2^bits 做除数导致满量程偏小、截断误差。记录 D17-new-001 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-001） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-001） |
| 关键 diff 与改动行数 | 新增 7 行、删除 1 行（hunks=1）；变更前 2 行→变更后 8 行；涉及源码/测试合计 27 行（记录 D17-new-001） |
| 测试/编译结果 | 修复前 3/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-new-001） |
| 耗时（墙钟） | 修复前运行 45.32 ms；修复后运行 34.44 ms；合计 79.76 ms（本机实测，记录 D17-new-001） |
| Token/费用口径 | 输入估算 34 token、输出估算 73 token，按示例单价折算 \$9.8e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-001） |
| 失败与修复过程 | 失败：首版未校验原始码范围与分辨率，且用 2^bits 做除数导致满量程偏小、截断误差。修复：补上 bits∈{10,12} 与 raw 范围校验，按 (raw×Vref)/(2^bits−1) 四舍五入。（记录 D17-new-001） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-001） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/adc-scale`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-001） |

#### 控制台输出摘要（D17-new-001）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(2048, 3300, 12) expected=1650 got=1650 / PASS T02 args=(1024, 3300, 12) expected=825 got=825 / FAIL T03 args=(4095, 3300, 12) expected=3300 got=3299 / FAIL T04 args=(512, 5000, 10) expected=2502 got=2500
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(512, 5000, 10) expected=2502 got=2502 / PASS T05 args=(4096, 3300, 12) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(0, 3300, 12) expected=0 got=0 / PASS 6/6
```

#### 关键 diff（D17-new-001）

```diff
--- before

+++ after

@@ -1,2 +1,8 @@

 def run(raw, vref_mv, bits):
-    return int(raw * vref_mv / (2 ** bits))
+    if bits not in (10, 12):
+        raise ValueError("bits")
+    if vref_mv <= 0:
+        raise ValueError("vref")
+    if raw < 0 or raw >= (1 << bits):
+        raise ValueError("raw")
+    return int((raw * vref_mv + ((1 << bits) - 1) // 2) // ((1 << bits) - 1))
```

## 风险矩阵：ADC 原始码到毫伏换算与量程校验主…（D17-new-001）

| 检查维度 | 「ADC 原始码到毫伏换算与量程校验主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-001） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-001） |
| 风险样例 | 是否覆盖首版未校验原始码范围与分辨率，且用 2^bits… | 反例、日志或测试用例 | 记录 D17-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-001 |

## 反模式提醒（D17-new-001）

1. **误区（D17-new-001）：** 在「ADC 原始码到毫伏换算与量程校验主机模型」中把「主机模型实测案例 adc-scale：ADC / 采样换算；任务书、环境…」当口号，没有写成可执行验收标准（D17-new-001）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-001）：** 处理「ADC 原始码到毫伏换算与量程校验主机模型」时忽略首版未校验原始码范围与分辨率，且用 2^bits… 的触发条件，只按顺利路径测试（D17-new-001）；**纠正：** 为 D17-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-001）：** 撰写「ADC 原始码到毫伏换算与量程校验主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D17-new-001）；**纠正：** 回到 D17-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-new-001）：** 推进「ADC 原始码到毫伏换算与量程校验主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-001）；**纠正：** 对 D17-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-001）：** 交付「ADC 原始码到毫伏换算与量程校验主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-001）；**纠正：** 为 D17-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D17-new-001）

- [ ] 已写明「ADC 原始码到毫伏换算与量程校验主机模型」的范围、禁止项与完成定义（D17-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +7/-1 行… 与 ADC / 采样换算（ADC 原始码到毫伏换算与量程校验主机… 实际版本一致（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- [ ] 已为首版未校验原始码范围与分辨率，且用 2^bits… 准备失败注入或反例检查（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）

## 参考与互链（D17-new-001）

- 配套深化页：[r04-deepen-001-adc-scale-deepen.md](r04-deepen-001-adc-scale-deepen.md)
- 同模块关联：[r04-009-crc8-frame.md](r04-009-crc8-frame.md)（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）

## 来源与核验日期（D17-new-001）

以下来源用于「ADC 原始码到毫伏换算与量程校验主机模型」口径核对（记录 D17-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）（补充：见「ADC 原始码到毫伏换算与量程校验主机模型」）

---

**上一篇**：[r03-deepen-012-spi-cs-timing](./r03-deepen-012-spi-cs-timing.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 过采样平均与移位舍入主机模型](./r04-002-adc-oversample.md)
