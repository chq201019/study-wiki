---
title: "多路电源上电时序与间隔校验主机模型"
description: "主机模型实测案例 power-seq：电源 / 时序；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "power-seq · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: power-seq
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 多路电源上电时序与间隔校验主机模型

本页处理「多路电源上电时序与间隔校验主机模型」中的具体环节——「主机模型实测案例 power-seq：电源 / 时序；任务书、环境、命令、diff、测试、耗时…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D17-new-013：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 事实速查表：多路电源上电时序与间隔校验主机模型（D17-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电源 / 时序（多路电源上电时序与间隔校验主机模型） · 记录 D17-new-013 |
| 主题焦点 | 主机模型实测案例 power-seq：电源 / 时序；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-013 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +22/-1 行（hunks=1），源码与测试合计 42 行 · 记录 D17-new-013 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-013 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-013 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-013 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-013 |

## 本页事实清单（D17-new-013）

- **事实 1：** 实测对象：power-seq「多路电源上电时序与间隔校验主机模型」，领域电源 / 时序，记录 D17-new-013
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「多路电源上电时序与间隔校验主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `power-seq` 目录运行
- **事实 4：** diff 事实：+22/-1 行（hunks=1），涉及源码/测试共 42 行
- **事实 5：** 测试事实：修复前 1/5（rc=1），修复后 5/5（rc=0），尾行 PASS 5/5
- **事实 6：** 耗时事实：修复前 35.49 ms，修复后 34.54 ms，合计 70.03 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 31 token、输出估算 204 token，折算 \$0.000254（示例单价口径）
- **事实 8：** 缺陷与修复：首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调、间隔上限与 RESET 顺序。修复：按允许电源集合、唯一性、单调时间、最大 gap 与 RESET 最后事件逐项校验并返回 OK。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「多路电源上电时序与间隔校验主机模型」）
- **事实 10：** 来源与复现：STM32G4 参考手册 RM0440 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/power-seq`，核验日期 2026-12-16

## 场景拆解与适用边界：多路电源上电时序与间隔校验主机模型（D17-new-013）

用「多路电源上电时序与间隔校验主机模型」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

团队复用时，把 power-seq 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调、间隔上限与 RESET 顺序。、把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据与成本口径输入估算 31 token、输出估算 204 token，按示例单价折算 \$0.000254（估算口径见页内），避免同类问题在电源 / 时序（多路电源上电时序与间隔校验主机模型） 上重复出现。

记录 D17-new-013 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及主机模型实测案例 power-seq：电源 / 时序；任务书、环境、命令、diff、测试… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 power-seq。

## 实践要点速览（D17-new-013）

1. **范围与完成定义。** 把「多路电源上电时序与间隔校验主机模型」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D17-new-013 的对象为电源 / 时序（多路电源上电时序与间隔校验主机模型），范围为电源 / 时序的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按电源 / 时序（多路电源上电时序与间隔校验主机模型） 的版本过滤；与主机模型实测案例 power-seq：电源 / 时序；任务书、环境、命令、diff、测试… 无关的长日志先裁剪成带路径的索引。本页输入标识 power-seq，来源锚点 STM32G4 参考手册 RM0440，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：命令 `python3 test_impl.py`；diff +22/-1 行（hunks=1），源码与测试合计 42 行；寄存器/配置项按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 逐位确认复位值、只读属性与写 1 清除语义。核验口径 D17-new-013：参数命令 `python3 test_impl.py`；diff +22/-1 行（hunks=1），源码与测试合计 42 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 落地「多路电源上电时序与间隔校验主机模型」的步骤是预检 → 最小改动 → `python3 test_impl.py` 验证 → 归档证据；`python3 test_impl.py` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D17-new-013：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 对「多路电源上电时序与间隔校验主机模型」的验收把修复前 1/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入命令输出、diff 摘要、修复前后测试计数与耗时 70.03 ms。通过标准（D17-new-013）：修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 70.03 ms。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调、间隔上限与 RESET 顺序。做一次故障注入，确认失败可复现且修复真实生效（补充：见「多路电源上电时序与间隔校验主机模型」）。反例记录（D17-new-013）：首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调、间隔上限与 RESET 顺序。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「多路电源上电时序与间隔校验主机模型」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「多路电源上电时序与间隔校验主机模型」）。边界记录（D17-new-013）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 31 token、输出估算 204 token，按示例单价折算 \$0.000254（估算口径见页内）。
8. **归档复查与迁移。** 本页结论只适用于已核验的主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）。复查安排（D17-new-013）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「多路电源上电时序与间隔校验主机模型」）。

### 实测记录与可复现数据（D17-new-013）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 多路电源上电时序与间隔校验主机模型；电源 / 时序；失败：首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调、间隔上限与 RESET 顺序。记录 D17-new-013 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-013） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-013） |
| 关键 diff 与改动行数 | 新增 22 行、删除 1 行（hunks=1）；变更前 2 行→变更后 23 行；涉及源码/测试合计 42 行（记录 D17-new-013） |
| 测试/编译结果 | 修复前 1/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-new-013） |
| 耗时（墙钟） | 修复前运行 35.49 ms；修复后运行 34.54 ms；合计 70.03 ms（本机实测，记录 D17-new-013） |
| Token/费用口径 | 输入估算 31 token、输出估算 204 token，按示例单价折算 \$0.000254；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-013） |
| 失败与修复过程 | 失败：首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调、间隔上限与 RESET 顺序。修复：按允许电源集合、唯一性、单调时间、最大 gap 与 RESET 最后事件逐项校验并返回 OK。（记录 D17-new-013） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-013） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/power-seq`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-013） |

#### 控制台输出摘要（D17-new-013）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=([('VIN', 0), ('VDD3V3', 2), ('VDD1V2', 4), ('RESET', 9)], 5) expected='OK' got='OK' / FAIL T02 args=([('VIN', 0), ('RESET', 2), ('VDD3V3', 4)], 5) expected='EXC:ValueError' got='OK' / FAIL T03 args=([('VIN', 0), ('VDD3V3', 2), ('VDD3V3', 4), ('RESET', 5)], 5) expected='EXC:ValueError' got='OK' / FAIL T04 args=([('VIN', 0), ('VDD3V3', 2), ('RESET', 12)], 5) expected='EXC:ValueError' got='OK'
# 修复后退出码 rc=0；输出尾行：
PASS T03 args=([('VIN', 0), ('VDD3V3', 2), ('VDD3V3', 4), ('RESET', 5)], 5) expected='EXC:ValueError' got='EXC:ValueError' / PASS T04 args=([('VIN', 0), ('VDD3V3', 2), ('RESET', 12)], 5) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=([('VDD3V3', 0), ('RESET', 2)], 5) expected='EXC:ValueError' got='EXC:ValueError' / PASS 5/5
```

#### 关键 diff（D17-new-013）

```diff
--- before

+++ after

@@ -1,2 +1,23 @@

 def run(events, max_gap_ms):
-    return "OK" if events else ""
+    allowed = ["VIN", "VDD3V3", "VDD1V2", "RESET"]
+    if not events or max_gap_ms < 1:
+        raise ValueError("input")
+    seen = set(); last_t = None; reset_t = None
+    for rail, t in events:
+        if rail not in allowed or rail in seen:
+            raise ValueError("rail")
+        if t < 0:
+            raise ValueError("time")
+        if rail == "VIN" and t != 0:
+            raise ValueError("vin")
```

## 证据与判定表：多路电源上电时序与间隔校验主机模型（D17-new-013）

| 检查维度 | 「多路电源上电时序与间隔校验主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-013） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-013） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-013） |
| 风险样例 | 是否覆盖首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调… | 反例、日志或测试用例 | 记录 D17-new-013 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-013 |

## 易错点对照（D17-new-013）

1. **误区（D17-new-013）：** 在「多路电源上电时序与间隔校验主机模型」中把「主机模型实测案例 power-seq：电源 / 时序；任务书、环境、命令…」当口号，没有写成可执行验收标准（D17-new-013）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-013）：** 处理「多路电源上电时序与间隔校验主机模型」时忽略首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调… 的触发条件，只按顺利路径测试（D17-new-013）；**纠正：** 为 D17-new-013 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-013）：** 撰写「多路电源上电时序与间隔校验主机模型」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D17-new-013）；**纠正：** 回到 D17-new-013 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-new-013）：** 推进「多路电源上电时序与间隔校验主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-013）；**纠正：** 对 D17-new-013 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-013）：** 交付「多路电源上电时序与间隔校验主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-013）；**纠正：** 为 D17-new-013 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D17-new-013）

- [ ] 已写明「多路电源上电时序与间隔校验主机模型」的范围、禁止项与完成定义（D17-new-013）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +22/-1 行… 与电源 / 时序（多路电源上电时序与间隔校验主机模型） 实际版本一致（D17-new-013）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）
- [ ] 已为首版只检查列表非空，未校验首事件 VIN@0、重复电源、时间单调… 准备失败注入或反例检查（D17-new-013）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）

## 相关页面（D17-new-013）

- 同模块关联：[r04-008-q15-clamp.md](r04-008-q15-clamp.md)（补充：见「多路电源上电时序与间隔校验主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「多路电源上电时序与间隔校验主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「多路电源上电时序与间隔校验主机模型」）

## 来源与核验日期（D17-new-013）

以下来源用于「多路电源上电时序与间隔校验主机模型」口径核对（记录 D17-new-013），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-013）（补充：见「多路电源上电时序与间隔校验主机模型」）

---

**上一篇**：[r04-012-encoder-quadrature](./r04-012-encoder-quadrature.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 差分模式有符号换算与单端/差分配置主机模型](./r04-deepen-001-adc-scale-deepen.md)
