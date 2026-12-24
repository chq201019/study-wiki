---
title: "ADC 中值滤波窗口校验与尖峰抑制主机模型"
description: "主机模型深化实测 adc-filter-deepen：ADC / 中值滤波；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-002-adc-oversample.md"
case_env: "adc-filter-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: adc-filter-deepen
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 中值滤波窗口校验与尖峰抑制主机模型

把「ADC 中值滤波窗口校验与尖峰抑制主机模型」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D17-deepen-002：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 场景事实卡：ADC 中值滤波窗口校验与尖峰抑制主…（D17-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ADC / 中值滤波（ADC 中值滤波窗口校验与尖峰抑制主机模型） · 记录 D17-deepen-002 |
| 主题焦点 | 主机模型深化实测 adc-filter-deepen：ADC / 中值滤波；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-002 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +7/-1 行（hunks=1），源码与测试合计 27 行 · 记录 D17-deepen-002 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-002 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-002 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-002 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-002 |

## 10 条具体事实（D17-deepen-002）

- **事实 1：** 实测对象：adc-filter-deepen「ADC 中值滤波窗口校验与尖峰抑制主机模型」，领域 ADC / 中值滤波，记录 D17-deepen-002
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `adc-filter-deepen` 目录运行
- **事实 4：** diff 事实：+7/-1 行（hunks=1），涉及源码/测试共 27 行（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- **事实 5：** 测试事实：修复前 2/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- **事实 6：** 耗时事实：修复前 36.47 ms，修复后 37.49 ms，合计 73.96 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 31 token、输出估算 57 token，折算 \$7.8e-05（示例单价口径）
- **事实 8：** 缺陷与修复：首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会 ZeroDivisionError。修复：改为排序取中位数，校验 3/5/7 奇数长度与 0..4095 样本范围，空列表报 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 ADC oneshot 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/adc-filter-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：ADC 中值滤波窗口校验与尖峰抑制主…（D17-deepen-002）

面对「ADC 中值滤波窗口校验与尖峰抑制主机模型」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「主机模型深化实测 adc-filter-deepen：ADC / 中值滤波；失败注入、边界…」展开。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）。对 ADC / 中值滤波（ADC 中值滤波窗口校验与尖峰抑制主机模型） 而言，特别要检查首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会 ZeroDivisionError。与把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D17-deepen-002）。

若本页 adc-filter-deepen 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本/章节 → 用 python3 test_impl.py 构造最小回归断言。修复后在记录 D17-deepen-002 中写明旧结论、新结论与复查日期。

## 落地步骤要点（D17-deepen-002）

1. **范围与完成定义。** 「ADC 中值滤波窗口校验与尖峰抑制主机模型」的第一项约束是写清目标与禁止项：只围绕主机模型深化实测 adc-filter-deepen：ADC / 中值滤波；失败注入、边界… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D17-deepen-002 的对象为 ADC / 中值滤波（ADC 中值滤波窗口校验与尖峰抑制主机模型），范围为 ADC / 中值滤波的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 整理「ADC 中值滤波窗口校验与尖峰抑制主机模型」输入时区分常驻规则、任务输入与按需证据三层：常驻层放环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU…，按需层只给与命令 `python3 test_impl.py`；diff +7/-1 行（hunks=1），源码与测试合计 27 行相关的片段，整份编译日志、历史会话寒暄与与案例无关的仓库文件全部排除。本页输入标识 adc-filter-deepen，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：命令 `python3 test_impl.py`；diff +7/-1 行（hunks=1），源码与测试合计 27 行；寄存器/配置项按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）。核验口径 D17-deepen-002：参数命令 `python3 test_impl.py`；diff +7/-1 行（hunks=1），源码与测试合计 27 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 落地「ADC 中值滤波窗口校验与尖峰抑制主机模型」的步骤是预检 → 最小改动 → `python3 test_impl.py` 验证 → 归档证据；`python3 test_impl.py` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D17-deepen-002：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 73.96 ms，diff +7/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-deepen-002）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 73.96 ms。
6. **失败模式与纠偏。** 最常见失误是把首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会 ZeroDivisionError。当成小问题跳过，结果在 ADC / 中值滤波（ADC 中值滤波窗口校验与尖峰抑制主机模型） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入。反例记录（D17-deepen-002）：首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会 ZeroDivisionError。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）。
7. **权限数据与成本边界。** 数据侧注意：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）。边界记录（D17-deepen-002）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 31 token、输出估算 57 token，按示例单价折算 \$7.8e-05（估算口径见页内）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）。复查安排（D17-deepen-002）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）。

### 实测记录与可复现数据（D17-deepen-002）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | ADC 中值滤波窗口校验与尖峰抑制主机模型；ADC / 中值滤波；失败：首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会 ZeroDivisionError。记录 D17-deepen-002 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-002） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-002） |
| 关键 diff 与改动行数 | 新增 7 行、删除 1 行（hunks=1）；变更前 2 行→变更后 8 行；涉及源码/测试合计 27 行（记录 D17-deepen-002） |
| 测试/编译结果 | 修复前 2/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-002） |
| 耗时（墙钟） | 修复前运行 36.47 ms；修复后运行 37.49 ms；合计 73.96 ms（本机实测，记录 D17-deepen-002） |
| Token/费用口径 | 输入估算 31 token、输出估算 57 token，按示例单价折算 \$7.8e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-002） |
| 失败与修复过程 | 失败：首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会 ZeroDivisionError。修复：改为排序取中位数，校验 3/5/7 奇数长度与 0..4095 样本范围，空列表报 ValueError。（记录 D17-deepen-002） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-002） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/adc-filter-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-002） |

#### 控制台输出摘要（D17-deepen-002）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=([100, 4095, 102],) expected=102 got=1432 / PASS T02 args=([0, 1, 2, 3, 4],) expected=2 got=2 / FAIL T03 args=([4095, 4095, 0, 0, 0, 0, 1],) expected=0 got=1170 / FAIL T04 args=([],) expected='EXC:ValueError' got='EXC:ZeroDivisionError'
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=([],) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=([1, 2, 4096],) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=([7, 7, 7],) expected=7 got=7 / PASS 6/6
```

#### 关键 diff（D17-deepen-002）

```diff
--- before

+++ after

@@ -1,2 +1,8 @@

 def run(samples):
-    return sum(samples) // len(samples)
+    if len(samples) not in (3, 5, 7):
+        raise ValueError("len")
+    for v in samples:
+        if v < 0 or v > 4095:
+            raise ValueError("sample")
+    s = sorted(samples)
+    return s[len(s) // 2]
```

## 验收判定表：ADC 中值滤波窗口校验与尖峰抑制主…（D17-deepen-002）

| 检查维度 | 「ADC 中值滤波窗口校验与尖峰抑制主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-002） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-002） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-002） |
| 风险样例 | 是否覆盖首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会… | 反例、日志或测试用例 | 记录 D17-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-002 |

## 反模式提醒（D17-deepen-002）

1. **误区（D17-deepen-002）：** 在「ADC 中值滤波窗口校验与尖峰抑制主机模型」中把「主机模型深化实测 adc-filter-deepen：ADC / 中值滤波…」当口号，没有写成可执行验收标准（D17-deepen-002）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-002）：** 处理「ADC 中值滤波窗口校验与尖峰抑制主机模型」时忽略首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会… 的触发条件，只按顺利路径测试（D17-deepen-002）；**纠正：** 为 D17-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-002）：** 撰写「ADC 中值滤波窗口校验与尖峰抑制主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D17-deepen-002）；**纠正：** 回到 D17-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-002）：** 推进「ADC 中值滤波窗口校验与尖峰抑制主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-002）；**纠正：** 对 D17-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-002）：** 交付「ADC 中值滤波窗口校验与尖峰抑制主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-002）；**纠正：** 为 D17-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D17-deepen-002）

- [ ] 已写明「ADC 中值滤波窗口校验与尖峰抑制主机模型」的范围、禁止项与完成定义（D17-deepen-002）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +7/-1 行… 与 ADC / 中值滤波（ADC 中值滤波窗口校验与尖峰抑制主机… 实际版本一致（D17-deepen-002）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- [ ] 已为首版用算术平均，单个 4095 尖峰把输出拉高，且空窗口会… 准备失败注入或反例检查（D17-deepen-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）

## 延伸页面（D17-deepen-002）

- 基础页：[r04-002-adc-oversample.md](r04-002-adc-oversample.md)
- 同模块关联：[r04-deepen-003-pwm-deadtime-deepen.md](r04-deepen-003-pwm-deadtime-deepen.md)（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）

## 来源与核验日期（D17-deepen-002）

以下来源用于「ADC 中值滤波窗口校验与尖峰抑制主机模型」口径核对（记录 D17-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-002）（补充：见「ADC 中值滤波窗口校验与尖峰抑制主机模型」）

---

**上一篇**：[ADC 差分模式有符号换算与单端/差分配置主机模型](./r04-deepen-001-adc-scale-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PWM 互补死区时间与有效占空比计算主机模型](./r04-deepen-003-pwm-deadtime-deepen.md)
