---
title: "NTC/温度传感器 ADC 换算与过温保护主机模型"
description: "主机模型实测案例 thermal-protect：电源 / 热保护；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "thermal-protect · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: thermal-protect
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# NTC/温度传感器 ADC 换算与过温保护主机模型

围绕「NTC/温度传感器 ADC 换算与过温保护主机模型」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「主机模型实测案例 thermal-protect：电源 / 热保护；任务书、环境、命令、diff、测试…」。本页记录 D17-new-011：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 场景锚点与输入事实：NTC/温度传感器 ADC…（D17-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电源 / 热保护（NTC/温度传感器 ADC 换算与过温保护主机模型） · 记录 D17-new-011 |
| 主题焦点 | 主机模型实测案例 thermal-protect：电源 / 热保护；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-011 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +5/-1 行（hunks=1），源码与测试合计 27 行 · 记录 D17-new-011 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-011 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-011 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-011 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-011 |

## 具体事实（10 项）（D17-new-011）

- **事实 1：** 实测对象：thermal-protect「NTC/温度传感器 ADC 换算与过温保护主机模型」，领域电源 / 热保护，记录 D17-new-011
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `thermal-protect` 目录运行
- **事实 4：** diff 事实：+5/-1 行（hunks=1），涉及源码/测试共 27 行
- **事实 5：** 测试事实：修复前 1/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- **事实 6：** 耗时事实：修复前 33.87 ms，修复后 41.38 ms，合计 75.25 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 55 token、输出估算 84 token，折算 \$0.000117（示例单价口径）
- **事实 8：** 缺陷与修复：首版先做整数除法 raw / adc_max 再乘参考电压，结果恒为 0，且未校验原始码上限与阈值。修复：先乘后除并四舍五入得到 mV，按 10 mV/°C 计算百分之一摄氏度，输出 (temp_centi_c, fault) 并校验输入。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 ADC oneshot 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/thermal-protect`，核验日期 2026-12-16

## 场景拆解与适用边界：NTC/温度传感器 ADC…（D17-new-011）

面对「NTC/温度传感器 ADC 换算与过温保护主机模型」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「主机模型实测案例 thermal-protect：电源 / 热保护；任务书、环境、命令…」展开。

本页 thermal-protect 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及主机模型实测案例 thermal-protect：电源 / 热保护；任务书、环境、命令… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对并标注验证方式（D17-new-011）。

记录 D17-new-011 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及主机模型实测案例 thermal-protect：电源 / 热保护；任务书、环境、命令… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 thermal-protect。

## 关键要点（8 条）（D17-new-011）

1. **范围与完成定义。** 处理「NTC/温度传感器 ADC 换算与过温保护主机模型」时先把完成定义落成可执行条件：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；改动范围限定在电源 / 热保护的最小可复现主机模型实验与验收证据，不顺手重构无关模块。记录 D17-new-011 的对象为电源 / 热保护（NTC/温度传感器 ADC 换算与过温保护主机模型），范围为电源 / 热保护的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 整理「NTC/温度传感器 ADC 换算与过温保护主机模型」输入时区分常驻规则、任务输入与按需证据三层：常驻层放环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU…，按需层只给与命令 `python3 test_impl.py`；diff +5/-1 行（hunks=1），源码与测试合计 27 行相关的片段，整份编译日志、历史会话寒暄与与案例无关的仓库文件全部排除。本页输入标识 thermal-protect，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 「NTC/温度传感器 ADC 换算与过温保护主机模型」涉及的核心事实包括命令 `python3 test_impl.py`；diff +5/-1 行（hunks=1），源码与测试合计 27 行与环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D17-new-011：参数命令 `python3 test_impl.py`；diff +5/-1 行（hunks=1），源码与测试合计 27 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 落地「NTC/温度传感器 ADC 换算与过温保护主机模型」的步骤是预检 → 最小改动 → `python3 test_impl.py` 验证 → 归档证据；`python3 test_impl.py` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D17-new-011：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 75.25 ms，diff +5/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-new-011）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 75.25 ms。
6. **失败模式与纠偏。** 「NTC/温度传感器 ADC 换算与过温保护主机模型」的风险清单至少包含首版先做整数除法 raw / adc_max 再乘参考电压，结果恒为 0，且未校验原始码上限与阈值…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D17-new-011）：首版先做整数除法 raw / adc_max 再乘参考电压，结果恒为 0，且未校验原始码上限与阈值…；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「NTC/温度传感器 ADC 换算与过温保护主机模型」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D17-new-011）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 55 token、输出估算 84 token，按示例单价折算 \$0.000117（估算口径见页内）。
8. **归档复查与迁移。** 把命令输出、diff 摘要、修复前后测试计数与耗时 75.25 ms 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑。复查安排（D17-new-011）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）。

### 实测记录与可复现数据（D17-new-011）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | NTC/温度传感器 ADC 换算与过温保护主机模型；电源 / 热保护；失败：首版先做整数除法 raw / adc_max 再乘参考电压，结果恒为 0，且未校验原始码上限与阈值。记录 D17-new-011 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-011） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-011） |
| 关键 diff 与改动行数 | 新增 5 行、删除 1 行（hunks=1）；变更前 4 行→变更后 8 行；涉及源码/测试合计 27 行（记录 D17-new-011） |
| 测试/编译结果 | 修复前 1/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-new-011） |
| 耗时（墙钟） | 修复前运行 33.87 ms；修复后运行 41.38 ms；合计 75.25 ms（本机实测，记录 D17-new-011） |
| Token/费用口径 | 输入估算 55 token、输出估算 84 token，按示例单价折算 \$0.000117；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-011） |
| 失败与修复过程 | 失败：首版先做整数除法 raw / adc_max 再乘参考电压，结果恒为 0，且未校验原始码上限与阈值。修复：先乘后除并四舍五入得到 mV，按 10 mV/°C 计算百分之一摄氏度，输出 (temp_centi_c, fault) 并校验输入。（记录 D17-new-011） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-011） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/thermal-protect`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-011） |

#### 控制台输出摘要（D17-new-011）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=(1024, 3300, 4095, 60) expected=(3250, False) got=(-5000, False) / FAIL T02 args=(4000, 3300, 4095, 60) expected=(27230, True) got=(-5000, False) / PASS T03 args=(0, 3300, 4095, 60) expected=(-5000, False) got=(-5000, False) / FAIL T04 args=(4096, 3300, 4095, 60) expected='EXC:ValueError' got=(28000, True)
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(4096, 3300, 4095, 60) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=(2048, 3300, 4095, 150) expected=(11500, False) got=(11500, False) / PASS T06 args=(1024, 3300, 4095, 200) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-new-011）

```diff
--- before

+++ after

@@ -1,3 +1,7 @@

 def run(raw, vref_mv, adc_max, limit_c):
-    mv = (raw // adc_max) * vref_mv
+    if adc_max < 1 or raw < 0 or raw > adc_max or vref_mv <= 0:
+        raise ValueError("adc")
+    if limit_c < -40 or limit_c > 150:
+        raise ValueError("limit")
+    mv = (raw * vref_mv + adc_max // 2) // adc_max
     temp_cc = (mv - 500) * 10
```

## 核对矩阵：NTC/温度传感器 ADC…（D17-new-011）

| 检查维度 | 「NTC/温度传感器 ADC 换算与过温保护主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-011） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-011） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-011） |
| 风险样例 | 是否覆盖首版先做整数除法 raw / adc_max 再乘参考电压，结果恒为… | 反例、日志或测试用例 | 记录 D17-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-011 |

## 常见误区（D17-new-011）

1. **误区（D17-new-011）：** 在「NTC/温度传感器 ADC 换算与过温保护主机模型」中把「主机模型实测案例 thermal-protect：电源 / 热保护；任务书…」当口号，没有写成可执行验收标准（D17-new-011）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-011）：** 处理「NTC/温度传感器 ADC 换算与过温保护主机模型」时忽略首版先做整数除法 raw / adc_max 再乘参考电压… 的触发条件，只按顺利路径测试（D17-new-011）；**纠正：** 为 D17-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-011）：** 撰写「NTC/温度传感器 ADC 换算与过温保护主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D17-new-011）；**纠正：** 回到 D17-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-new-011）：** 推进「NTC/温度传感器 ADC 换算与过温保护主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-011）；**纠正：** 对 D17-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-011）：** 交付「NTC/温度传感器 ADC 换算与过温保护主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-011）；**纠正：** 为 D17-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D17-new-011）

- [ ] 已写明「NTC/温度传感器 ADC 换算与过温保护主机模型」的范围、禁止项与完成定义（D17-new-011）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D17-new-011）（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +5/-1 行… 与电源 / 热保护（NTC/温度传感器 ADC… 实际版本一致（D17-new-011）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-011）（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- [ ] 已为首版先做整数除法 raw / adc_max 再乘参考电压… 准备失败注入或反例检查（D17-new-011）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-011）（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-011）（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-011）（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）

## 延伸阅读（D17-new-011）

- 同模块关联：[r04-002-adc-oversample.md](r04-002-adc-oversample.md)（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）

## 来源与核验日期（D17-new-011）

以下来源用于「NTC/温度传感器 ADC 换算与过温保护主机模型」口径核对（记录 D17-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）（补充：见「NTC/温度传感器 ADC 换算与过温保护主机模型」）

---

**上一篇**：[BMS 电芯均衡阈值与迟滞状态机主机模型](./r04-010-bms-balance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r04-012-encoder-quadrature](./r04-012-encoder-quadrature.md)
