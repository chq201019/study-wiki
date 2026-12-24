---
title: "Buck 占空比效率修正与压差保护主机模型"
description: "主机模型实测案例 buck-duty：电源 / Buck；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "buck-duty · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: buck-duty
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck 占空比效率修正与压差保护主机模型

把「Buck 占空比效率修正与压差保护主机模型」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D17-new-006：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 场景锚点与输入事实：Buck 占空比效率修正与压差保护主…（D17-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电源 / Buck（Buck 占空比效率修正与压差保护主机模型） · 记录 D17-new-006 |
| 主题焦点 | 主机模型实测案例 buck-duty：电源 / Buck；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-006 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +10/-1 行（hunks=1），源码与测试合计 30 行 · 记录 D17-new-006 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-006 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-006 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-006 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-006 |

## 具体事实（10 项）（D17-new-006）

- **事实 1：** 实测对象：buck-duty「Buck 占空比效率修正与压差保护主机模型」，领域电源 / Buck，记录 D17-new-006
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `buck-duty` 目录运行
- **事实 4：** diff 事实：+10/-1 行（hunks=1），涉及源码/测试共 30 行（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- **事实 5：** 测试事实：修复前 0/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- **事实 6：** 耗时事实：修复前 34.18 ms，修复后 32.08 ms，合计 66.26 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 35 token、输出估算 102 token，折算 \$0.000133（示例单价口径）
- **事实 8：** 缺陷与修复：首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束。修复：按 D=Vout/(Vin×η) 计算千分比并四舍五入，校验参数与压差边界。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- **事实 10：** 来源与复现：STM32G4 参考手册 RM0440 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/buck-duty`，核验日期 2026-12-16

## 场景拆解与适用边界：Buck 占空比效率修正与压差保护主…（D17-new-006）

用「Buck 占空比效率修正与压差保护主机模型」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

团队复用时，把 buck-duty 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束。、把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据与成本口径输入估算 35 token、输出估算 102 token，按示例单价折算 \$0.000133（估算口径见页内），避免同类问题在电源 / Buck（Buck 占空比效率修正与压差保护主机模型） 上重复出现。

若本页 buck-duty 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 python3 test_impl.py 构造最小回归断言。修复后在记录 D17-new-006 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D17-new-006）

1. **范围与完成定义。** 处理「Buck 占空比效率修正与压差保护主机模型」时先把完成定义落成可执行条件：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；改动范围限定在电源 / Buck 的最小可复现主机模型实验与验收证据，不顺手重构无关模块。记录 D17-new-006 的对象为电源 / Buck（Buck 占空比效率修正与压差保护主机模型），范围为电源 / Buck 的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「Buck 占空比效率修正与压差保护主机模型」）。本页输入标识 buck-duty，来源锚点 STM32G4 参考手册 RM0440，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 事实层先锁定版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3），再引用环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 与命令 `python3 test_impl.py`；diff +10/-1 行（hunks=1），源码与测试合计 30 行；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D17-new-006：参数命令 `python3 test_impl.py`；diff +10/-1 行（hunks=1），源码与测试合计 30 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 用 `python3 test_impl.py` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `python3 test_impl.py` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「Buck 占空比效率修正与压差保护主机模型」）。步骤记录 D17-new-006：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 以 `python3 test_impl.py` 为主验证命令，记录修复后 6/6 通过，耗时合计 66.26 ms，diff +10/-1 行，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D17-new-006）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 66.26 ms。
6. **失败模式与纠偏。** 最常见失误是把首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束。当成小问题跳过，结果在电源 / Buck（Buck 占空比效率修正与压差保护主机模型） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入。反例记录（D17-new-006）：首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「Buck 占空比效率修正与压差保护主机模型」）。
7. **权限数据与成本边界。** 数据侧注意：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「Buck 占空比效率修正与压差保护主机模型」）。边界记录（D17-new-006）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 35 token、输出估算 102 token，按示例单价折算 \$0.000133（估算口径见页内）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `python3 test_impl.py` 与关键边界样例，确认修复后 6/6 通过，耗时合计 66.26 ms，diff +10/-1 行未退化后再切换并保留回滚路径。复查安排（D17-new-006）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「Buck 占空比效率修正与压差保护主机模型」）。

### 实测记录与可复现数据（D17-new-006）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | Buck 占空比效率修正与压差保护主机模型；电源 / Buck；失败：首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束。记录 D17-new-006 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-006） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-006） |
| 关键 diff 与改动行数 | 新增 10 行、删除 1 行（hunks=1）；变更前 2 行→变更后 11 行；涉及源码/测试合计 30 行（记录 D17-new-006） |
| 测试/编译结果 | 修复前 0/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-new-006） |
| 耗时（墙钟） | 修复前运行 34.18 ms；修复后运行 32.08 ms；合计 66.26 ms（本机实测，记录 D17-new-006） |
| Token/费用口径 | 输入估算 35 token、输出估算 102 token，按示例单价折算 \$0.000133；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-006） |
| 失败与修复过程 | 失败：首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束。修复：按 D=Vout/(Vin×η) 计算千分比并四舍五入，校验参数与压差边界。（记录 D17-new-006） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-006） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/buck-duty`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-006） |

#### 控制台输出摘要（D17-new-006）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=(12000, 5000, 900) expected=463 got=416 / FAIL T02 args=(8000, 3300, 850) expected=485 got=412 / FAIL T03 args=(5000, 5000, 1000) expected='EXC:ValueError' got=1000 / FAIL T04 args=(12000, 5000, 0) expected='EXC:ValueError' got=416
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(12000, 5000, 0) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=(12000, 11000, 900) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(3300, 3300, 1000) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-new-006）

```diff
--- before

+++ after

@@ -1,2 +1,11 @@

 def run(vin_mv, vout_mv, eff_permille):
-    return vout_mv * 1000 // vin_mv
+    if vin_mv <= 0 or vout_mv <= 0:
+        raise ValueError("v")
+    if eff_permille <= 0 or eff_permille > 1000:
+        raise ValueError("eff")
+    if vout_mv >= vin_mv:
+        raise ValueError("dropout")
+    if vout_mv * 1000 >= vin_mv * eff_permille:
+        raise ValueError("duty")
+    den = vin_mv * eff_permille
+    return (vout_mv * 1000000 + den // 2) // den
```

## 核对矩阵：Buck 占空比效率修正与压差保护主…（D17-new-006）

| 检查维度 | 「Buck 占空比效率修正与压差保护主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-006） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-006） |
| 风险样例 | 是否覆盖首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束。| 反例、日志或测试用例 | 记录 D17-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-006 |

## 反模式提醒（D17-new-006）

1. **误区（D17-new-006）：** 在「Buck 占空比效率修正与压差保护主机模型」中把「主机模型实测案例 buck-duty：电源 / Buck；任务书、环境、命令…」当口号，没有写成可执行验收标准（D17-new-006）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-006）：** 处理「Buck 占空比效率修正与压差保护主机模型」时忽略首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束… 的触发条件，只按顺利路径测试（D17-new-006）；**纠正：** 为 D17-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-006）：** 撰写「Buck 占空比效率修正与压差保护主机模型」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D17-new-006）；**纠正：** 回到 D17-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-new-006）：** 推进「Buck 占空比效率修正与压差保护主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-006）；**纠正：** 对 D17-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-006）：** 交付「Buck 占空比效率修正与压差保护主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-006）；**纠正：** 为 D17-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D17-new-006）

- [ ] 已写明「Buck 占空比效率修正与压差保护主机模型」的范围、禁止项与完成定义（D17-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +10/-1 行… 与电源 / Buck（Buck 占空比效率修正与压差保护主机模… 实际版本一致（D17-new-006）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- [ ] 已为首版忽略转换效率且未校验输入电压、效率与 Vout<Vin 约束… 准备失败注入或反例检查（D17-new-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）

## 延伸阅读（D17-new-006）

- 配套深化页：[r04-deepen-006-buck-duty-deepen.md](r04-deepen-006-buck-duty-deepen.md)
- 同模块关联：[r04-012-encoder-quadrature.md](r04-012-encoder-quadrature.md)（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck 占空比效率修正与压差保护主机模型」）

## 来源与核验日期（D17-new-006）

以下来源用于「Buck 占空比效率修正与压差保护主机模型」口径核对（记录 D17-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-006）（补充：见「Buck 占空比效率修正与压差保护主机模型」）

---

**上一篇**：[库仑计数充放电积分与符号校验主机模型](./r04-005-coulomb-count.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电机 PWM 目标斜率限幅主机模型](./r04-007-motor-ramp.md)
