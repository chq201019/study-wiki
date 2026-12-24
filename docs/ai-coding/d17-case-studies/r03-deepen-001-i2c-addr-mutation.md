---
title: "深化实测：I2C 地址校验变异测试与边界注入"
description: "主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r03-001-i2c-address-rw.md"
case_env: "i2c-addr-mutation · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: i2c-addr-mutation
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel I2C 子系统文档 · https://docs.kernel.org/i2c/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化实测：I2C 地址校验变异测试与边界注入

面对「深化实测：I2C 地址校验变异测试与边界注入」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界/变异用例…」展开。本页锚点：命令 `python3 test_impl.py`；diff +3/-2 行（hunks=1），涉及文件 23 行；验收以 `python3 test_impl.py` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑」为准（核验日期 2026-12-16，记录 D17-deepen-001）。

## 事实锚点（D17-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | I2C / 变异测试（深化实测：I2C 地址校验变异测试与边界注入） · 记录 D17-deepen-001 |
| 主题焦点 | 主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-001 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +3/-2 行（hunks=1），涉及文件 23 行 · 记录 D17-deepen-001 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-001 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-001 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-001 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-001 |

## 场景拆解与适用边界（D17-deepen-001）

页面 i2c-addr-mutation（D17-deepen-001）讨论的主题是「深化实测：I2C 地址校验变异测试与边界注入」。实际落地时，把主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界/变异用例… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 I2C 文档的当前版本与日期。

本页 i2c-addr-mutation 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界/变异用例… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档核对并标注验证方式（记录 D17-deepen-001）。

对 i2c-addr-mutation 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档的版本更新与条款变化，定期检查对抗用例把 0x7F 与 0x00 漏进测试集，并有 rw 为布尔值 True 的类型混淆… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D17-deepen-001）。

## 实践要点速览（D17-deepen-001）

1. **目标与边界。** 围绕「深化实测：I2C 地址校验变异测试与边界注入」，本页把「主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C / 变异测试的最小可复现主机模型实验与验收证据，不顺手改写无关模块。对象是 I2C / 变异测试（深化实测：I2C 地址校验变异测试与边界注入），所有结论都要落到命令 `python3 test_impl.py`；diff +3/-2 行（hunks=1），涉及文件 23 行与一条可执行的验收命令上，而不是停留在概念解释。围绕 D17-deepen-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-deepen-001）。
2. **输入与上下文。** 为「深化实测：I2C 地址校验变异测试与边界注入」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档为主来源，环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 作为核对字段与反例来源。把整份编译日志、历史会话寒暄与与案例无关的仓库文件排除在主上下文之外，用文件路径和行号按需引用，保证「深化实测：I2C 地址校验变异测试与边界注入」的每次判断都能回溯到原始证据。对于 D17-deepen-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
3. **事实与参数。** 关键事实以命令 `python3 test_impl.py`；diff +3/-2 行（hunks=1），涉及文件 23 行为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D17-deepen-001。围绕 D17-deepen-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-deepen-001）。
4. **执行与步骤。** 执行按小步推进：先用 `python3 test_impl.py` 建立基线，再完成「主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界…」的最小改动，每一步运行 `python3 test_impl.py` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C / 变异测试的最小可复现主机模型实验与验收证据」的原始目标重新拆分。在 D17-deepen-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-001）。
5. **验证与证据。** 验收证据必须覆盖修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑：修复前 4/5 通过（rc=1），修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据。复验时对照修复后 5/5 通过，耗时合计 61.37 ms，diff +3/-2 行；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。本页记录 D17-deepen-001 要求把「深化实测：I2C 地址校验变异测试与边界注入」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把对抗用例把 0x7F 与 0x00 漏进测试集，并有 rw 为布尔值 True 的类型混淆，5 项中 2 项未覆盖。当成小问题跳过，结果在 I2C / 变异测试（深化实测：I2C 地址校验变异测试与边界注入） 上表现为间歇性故障、重复返工或无法复现的回归。反例：把把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D17-deepen-001）。本页记录 D17-deepen-001 要求把「深化实测：I2C 地址校验变异测试与边界注入」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：输入估算 40 token、输出估算 51 token，按示例单价折算 \$7.3e-05（估算口径见页内）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。本页记录 D17-deepen-001 要求把「深化实测：I2C 地址校验变异测试与边界注入」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「深化实测：I2C 地址校验变异测试与边界注入」的适用边界、主机模型深化实测 i2c-addr-mutation：I2C / 变异测试；失败注入、边界… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。本页结论只适用于已核验的主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D17-deepen-001）。在 D17-deepen-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-001）。

## 实测记录与可复现数据（D17-deepen-001）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 深化实测：I2C 地址校验变异测试与边界注入；I2C / 变异测试；失败：对抗用例把 0x7F 与 0x00 漏进测试集，并有 rw 为布尔值 True 的类型混淆，5 项中 2 项未覆盖。记录 D17-deepen-001 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-001） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-001） |
| 关键 diff 与改动行数 | 新增 3 行、删除 2 行（hunks=1）；变更前 3 行→变更后 4 行；涉及源码/测试合计 23 行（记录 D17-deepen-001） |
| 测试/编译结果 | 修复前 4/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-deepen-001） |
| 耗时（墙钟） | 修复前运行 26.77 ms；修复后运行 34.6 ms；合计 61.37 ms（本机实测，记录 D17-deepen-001） |
| Token/费用口径 | 输入估算 40 token、输出估算 51 token，按示例单价折算 \$7.3e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-001） |
| 失败与修复过程 | 失败：对抗用例把 0x7F 与 0x00 漏进测试集，并有 rw 为布尔值 True 的类型混淆，5 项中 2 项未覆盖。修复：补齐 0x00/0x7F 边界与 rw in (0,1) 严格类型判断，拒绝 bool 隐式相等后 5/5 通过。（记录 D17-deepen-001） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-001） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/i2c-addr-mutation`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-001） |

### 修复前失败输出与关键 diff（D17-deepen-001）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=[0, 0] expected=True got=True / PASS T02 args=[127, 1] expected=True got=True / PASS T03 args=[128, 0] expected=False got=False / FAIL T04 args=[60, True] expected=False got=True
# 修复后退出码 rc=0；输出尾行：
PASS T03 args=[128, 0] expected=False got=False / PASS T04 args=[60, True] expected=False got=False / PASS T05 args=['0x3C', 0] expected=False got=False / PASS 5/5
```

```diff
--- before

+++ after

@@ -1,3 +1,4 @@

 def run(addr, rw):
-    if not isinstance(addr, int): return False
-    return 0 <= addr <= 0x7F
+    if isinstance(addr, bool) or isinstance(rw, bool): return False
+    if not isinstance(addr, int) or not isinstance(rw, int): return False
+    return 0 <= addr <= 0x7F and rw in (0, 1)
```

## 核验对照表（D17-deepen-001）

| 检查维度 | 「深化实测：I2C 地址校验变异测试与边界注入」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-001） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-001） |
| 风险样例 | 是否覆盖对抗用例把 0x7F 与 0x00 漏进测试集，并有 rw 为布尔值… | 反例、日志或测试用例 | 记录 D17-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-001 |

## 典型失败与纠正（D17-deepen-001）

1. **误区（D17-deepen-001）：** 在「深化实测：I2C 地址校验变异测试与边界注入」中把「主机模型深化实测 i2c-addr-mutation：I2C / 变异测试…」当成口号，没有写成可执行验收标准（D17-deepen-001）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-001）：** 处理「深化实测：I2C 地址校验变异测试与边界注入」时忽略对抗用例把 0x7F 与 0x00 漏进测试集，并有 rw 为布尔值… 的触发条件，只按顺利路径测试（D17-deepen-001）；**纠正：** 为 D17-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-001）：** 撰写「深化实测：I2C 地址校验变异测试与边界注入」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D17-deepen-001）；**纠正：** 回到 D17-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-deepen-001）：** 推进「深化实测：I2C 地址校验变异测试与边界注入」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-001）；**纠正：** 对 D17-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-001）：** 交付「深化实测：I2C 地址校验变异测试与边界注入」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-001）；**纠正：** 为 D17-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D17-deepen-001）

- [ ] 已写明「深化实测：I2C 地址校验变异测试与边界注入」的范围、禁止项与完成定义（D17-deepen-001）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-001）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +3/-2 行… 与 I2C / 变异测试（深化实测：I2C 地址校验变异测试与边界注入） 实际版本一致（D17-deepen-001）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-001）
- [ ] 已为对抗用例把 0x7F 与 0x00 漏进测试集，并有 rw 为布尔值… 准备失败注入或反例检查（D17-deepen-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-001）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-001）

## 延伸与互链（D17-deepen-001）

- 基础页：[r03-001-i2c-address-rw.md](r03-001-i2c-address-rw.md)
- 同模块关联：[r03-deepen-011-uart-checksum-flags.md](r03-deepen-011-uart-checksum-flags.md)
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-deepen-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-deepen-001）

## 参考来源（D17-deepen-001）

以下来源用于「深化实测：I2C 地址校验变异测试与边界注入」口径核对（记录 D17-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-001）
- Linux Kernel I2C 子系统文档：[https://docs.kernel.org/i2c/index.html](https://docs.kernel.org/i2c/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-001）

---

**上一篇**：[CAN 错误计数 TEC/REC 状态迁移主机模型](./r03-012-can-tec-rec.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化实测：I2C 重试与总线超时联动失败复盘](./r03-deepen-002-i2c-retry-timeout.md)
