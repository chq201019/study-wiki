---
title: "PWM 互补死区时间与有效占空比计算主机模型"
description: "主机模型深化实测 pwm-deadtime-deepen：PWM / 半桥死区；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r04-003-pwm-duty.md"
case_env: "pwm-deadtime-deepen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: pwm-deadtime-deepen
sources:
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 互补死区时间与有效占空比计算主机模型

用「PWM 互补死区时间与有效占空比计算主机模型」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D17-deepen-003：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 输入与约束锚点：PWM 互补死区时间与有效占空比计算…（D17-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | PWM / 半桥死区（PWM 互补死区时间与有效占空比计算主机模型） · 记录 D17-deepen-003 |
| 主题焦点 | 主机模型深化实测 pwm-deadtime-deepen：PWM / 半桥死区；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-003 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +8/-2 行（hunks=1），源码与测试合计 28 行 · 记录 D17-deepen-003 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-003 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-003 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-003 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-003 |

## 事实与参数记录（D17-deepen-003）

- **事实 1：** 实测对象：pwm-deadtime-deepen「PWM 互补死区时间与有效占空比计算主机模型」，领域 PWM / 半桥死区，记录 D17-deepen-003
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `pwm-deadtime-deepen` 目录运行
- **事实 4：** diff 事实：+8/-2 行（hunks=1），涉及源码/测试共 28 行
- **事实 5：** 测试事实：修复前 0/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- **事实 6：** 耗时事实：修复前 37.36 ms，修复后 43.63 ms，合计 80.99 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 49 token、输出估算 93 token，折算 \$0.000126（示例单价口径）
- **事实 8：** 缺陷与修复：首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。修复：校验 deadtime 两侧小于周期、占空比 0–1000，返回高/低脉宽 ns 与 deadtime 三元组。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 MCPWM 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/pwm-deadtime-deepen`，核验日期 2026-12-16

## 场景拆解与适用边界：PWM 互补死区时间与有效占空比计算…（D17-deepen-003）

围绕「PWM 互补死区时间与有效占空比计算主机模型」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「主机模型深化实测 pwm-deadtime-deepen：PWM / 半桥死区；失败注入…」。

团队复用时，把 pwm-deadtime-deepen 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。、把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据与成本口径输入估算 49 token、输出估算 93 token，按示例单价折算 \$0.000126（估算口径见页内），避免同类问题在 PWM / 半桥死区（PWM 互补死区时间与有效占空比计算主机模型） 上重复出现。

若本页 pwm-deadtime-deepen 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 MCPWM 文档核对版本/章节 → 用 python3 test_impl.py 构造最小回归断言。修复后在记录 D17-deepen-003 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D17-deepen-003）

1. **范围与完成定义。** 在「PWM 互补死区时间与有效占空比计算主机模型」开始前固定范围：对象是 PWM / 半桥死区（PWM 互补死区时间与有效占空比计算主机模型），验收以「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」为唯一完成定义，超出部分记录到后续清单。记录 D17-deepen-003 的对象为 PWM / 半桥死区（PWM 互补死区时间与有效占空比计算主机模型），范围为 PWM / 半桥死区的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 MCPWM 文档的官方章节与本地命令输出放在同一证据目录，按 PWM / 半桥死区（PWM 互补死区时间与有效占空比计算主机模型） 的版本过滤；与主机模型深化实测 pwm-deadtime-deepen：PWM / 半桥死区；失败注入… 无关的长日志先裁剪成带路径的索引。本页输入标识 pwm-deadtime-deepen，来源锚点 ESP-IDF ESP32-S3 MCPWM 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 把「PWM 互补死区时间与有效占空比计算主机模型」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D17-deepen-003：参数命令 `python3 test_impl.py`；diff +8/-2 行（hunks=1），源码与测试合计 28 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`python3 test_impl.py` 采集基线，修改后执行 `python3 test_impl.py` 比较修复前后输出，失败则回退到上一可复现点（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）。步骤记录 D17-deepen-003：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 验证证据必须覆盖修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑：保留命令输出、diff 摘要、修复前后测试计数与耗时 80.99 ms，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据。通过标准（D17-deepen-003）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 80.99 ms。
6. **失败模式与纠偏。** 重点检查首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。与把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）。反例记录（D17-deepen-003）：首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）。边界记录（D17-deepen-003）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 49 token、输出估算 93 token，按示例单价折算 \$0.000126（估算口径见页内）。
8. **归档复查与迁移。** 交付后写清「PWM 互补死区时间与有效占空比计算主机模型」的适用边界、主机模型深化实测 pwm-deadtime-deepen：PWM / 半桥死区；失败注入… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D17-deepen-003）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）。

### 实测记录与可复现数据（D17-deepen-003）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | PWM 互补死区时间与有效占空比计算主机模型；PWM / 半桥死区；失败：首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。记录 D17-deepen-003 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-003） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-003） |
| 关键 diff 与改动行数 | 新增 8 行、删除 2 行（hunks=1）；变更前 3 行→变更后 9 行；涉及源码/测试合计 28 行（记录 D17-deepen-003） |
| 测试/编译结果 | 修复前 0/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-deepen-003） |
| 耗时（墙钟） | 修复前运行 37.36 ms；修复后运行 43.63 ms；合计 80.99 ms（本机实测，记录 D17-deepen-003） |
| Token/费用口径 | 输入估算 49 token、输出估算 93 token，按示例单价折算 \$0.000126；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-003） |
| 失败与修复过程 | 失败：首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。修复：校验 deadtime 两侧小于周期、占空比 0–1000，返回高/低脉宽 ns 与 deadtime 三元组。（记录 D17-deepen-003） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-003） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/pwm-deadtime-deepen`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-003） |

#### 控制台输出摘要（D17-deepen-003）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=(50000, 500, 500) expected=(24500, 24500, 500) got=(25000, 25000, 0) / FAIL T02 args=(50000, 500, 1000) expected=(49000, 0, 500) got=(50000, 0, 0) / FAIL T03 args=(50000, 500, 0) expected=(0, 49000, 500) got=(0, 50000, 0) / FAIL T04 args=(50000, 25000, 500) expected='EXC:ValueError' got=(25000, 25000, 0)
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(50000, 25000, 500) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=(50000, -1, 500) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(50000, 500, 1001) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-deepen-003）

```diff
--- before

+++ after

@@ -1,3 +1,9 @@

 def run(period_ns, deadtime_ns, duty_permille):
-    high = period_ns * duty_permille // 1000
-    return (high, period_ns - high, 0)
+    if deadtime_ns < 0 or 2 * deadtime_ns >= period_ns:
+        raise ValueError("deadtime")
+    if duty_permille < 0 or duty_permille > 1000:
+        raise ValueError("duty")
+    active = period_ns - 2 * deadtime_ns
+    high = (active * duty_permille + 500) // 1000
+    low = active - high
+    return (high, low, deadtime_ns)
```

## 记录与判定表：PWM 互补死区时间与有效占空比计算…（D17-deepen-003）

| 检查维度 | 「PWM 互补死区时间与有效占空比计算主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 MCPWM 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-003） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-003） |
| 风险样例 | 是否覆盖首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。| 反例、日志或测试用例 | 记录 D17-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-003 |

## 失败样例（D17-deepen-003）

1. **误区（D17-deepen-003）：** 在「PWM 互补死区时间与有效占空比计算主机模型」中把「主机模型深化实测 pwm-deadtime-deepen：PWM /…」当口号，没有写成可执行验收标准（D17-deepen-003）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-003）：** 处理「PWM 互补死区时间与有效占空比计算主机模型」时忽略首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。的触发条件，只按顺利路径测试（D17-deepen-003）；**纠正：** 为 D17-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-003）：** 撰写「PWM 互补死区时间与有效占空比计算主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 MCPWM 文档（D17-deepen-003）；**纠正：** 回到 D17-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-deepen-003）：** 推进「PWM 互补死区时间与有效占空比计算主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-003）；**纠正：** 对 D17-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-003）：** 交付「PWM 互补死区时间与有效占空比计算主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-003）；**纠正：** 为 D17-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D17-deepen-003）

- [ ] 已写明「PWM 互补死区时间与有效占空比计算主机模型」的范围、禁止项与完成定义（D17-deepen-003）
- [ ] 已核对 ESP-IDF ESP32-S3 MCPWM 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +8/-2 行… 与 PWM / 半桥死区（PWM 互补死区时间与有效占空比计算主… 实际版本一致（D17-deepen-003）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- [ ] 已为首版未从周期扣除两侧死区，且允许死区超过周期导致负脉宽。准备失败注入或反例检查（D17-deepen-003）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）

## 相关条目（D17-deepen-003）

- 基础页：[r04-003-pwm-duty.md](r04-003-pwm-duty.md)
- 同模块关联：[r04-deepen-006-buck-duty-deepen.md](r04-deepen-006-buck-duty-deepen.md)（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）

## 来源与核验日期（D17-deepen-003）

以下来源用于「PWM 互补死区时间与有效占空比计算主机模型」口径核对（记录 D17-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-003）（补充：见「PWM 互补死区时间与有效占空比计算主机模型」）

---

**上一篇**：[ADC 中值滤波窗口校验与尖峰抑制主机模型](./r04-deepen-002-adc-filter-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电池 OCV 温度修正与查表边界主机模型](./r04-deepen-004-battery-ocv-deepen.md)
