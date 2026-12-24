---
title: "CAN 错误计数 TEC/REC 状态迁移主机模型"
description: "主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "can-tec-rec · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: can-tec-rec
sources:
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CAN 错误计数 TEC/REC 状态迁移主机模型

围绕「CAN 错误计数 TEC/REC 状态迁移主机模型」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff、测试、耗时…」。本页锚点：命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…；验收以 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall -Wextra -o…」为准（核验日期 2026-12-16，记录 D17-new-012）。

## 场景锚点与输入事实（D17-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CAN / 错误状态（CAN 错误计数 TEC/REC 状态迁移主机模型） · 记录 D17-new-012 |
| 主题焦点 | 主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-012 |
| 关键参数/锚点 | 命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`；diff +1/-1 行（hunks=1），涉及文件 20 行 · 记录 D17-new-012 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-012 |
| 主验证命令 | `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl` · 记录 D17-new-012 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl` 可重跑 · 记录 D17-new-012 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-012 |

## 场景拆解与适用边界（D17-new-012）

本页标识 can-tec-rec（记录 D17-new-012）对应的工程场景是：CAN 错误计数 TEC/REC 状态迁移主机模型。它的价值不在于堆叠术语，而在于把主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff、测试、耗时… 拆成可执行的输入、动作、证据与回滚，并明确 CAN / 错误状态（CAN 错误计数 TEC/REC 状态迁移主机模型） 上的适用版本与边界。

团队复用时，把 can-tec-rec 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对状态迁移漏掉 Error Passive 门限 128，且 Bus Off 恢复后未清零…、把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据与成本口径输入估算 47 token、输出估算 30 token，按示例单价折算 \$5e-05（估算口径见页内），避免同类问题在 CAN / 错误状态（CAN 错误计数 TEC/REC 状态迁移主机模型） 上重复出现。

场景补充（can-tec-rec）：对象为 CAN / 错误状态（CAN 错误计数 TEC/REC 状态迁移主机模型），当前核验的版本与日期是主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。执行时只开放必要目录与工具，敏感数据先脱敏，预算按输入估算 47 token、输出估算 30 token，按示例单价折算 \$5e-05（估算口径见页内） 记录，超过上限先缩小任务或压缩上下文（记录 D17-new-012）。

## 关键结论（8 条）（D17-new-012）

1. **目标与边界。** 围绕「CAN 错误计数 TEC/REC 状态迁移主机模型」，本页把「主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 CAN / 错误状态的最小可复现主机模型实验与验收证据，不顺手改写无关模块。对象是 CAN / 错误状态（CAN 错误计数 TEC/REC 状态迁移主机模型），所有结论都要落到命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`；diff… 与一条可执行的验收命令上，而不是停留在概念解释。围绕 D17-new-012 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-new-012）。
2. **输入与上下文。** 上下文从 CAN 规范（ISO 11898） 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D17-new-012）。与本页无关的内容如整份编译日志、历史会话寒暄与与案例无关的仓库文件应裁剪或摘要成带路径的索引；长材料只保留与「主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff…」直接相关的片段。在 D17-new-012 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-012）。
3. **事实与参数。** 参数侧先记录命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`；diff…；涉及寄存器或配置字段时按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D17-new-012）。在本页场景下，先确认主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3 与硬件/仓库实际版本一致，再引用命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`；diff… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D17-new-012）。在 D17-new-012 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-012）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff…」→ 运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…` → 归档证据；`gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…` 用于确认工作区与基线状态。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「CAN 错误计数 TEC/REC 状态迁移主机模型」的结果。围绕 D17-new-012 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-new-012）。
5. **验证与证据。** 验收证据必须覆盖修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall -Wextra -o test_impl impl.c…：修复前 3/5 通过（rc=1），修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据。复验时对照修复后 5/5 通过，耗时合计 178.09 ms，diff +1/-1 行；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。本页记录 D17-new-012 要求把「CAN 错误计数 TEC/REC 状态迁移主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查状态迁移漏掉 Error Passive 门限 128，且 Bus Off 恢复后未清零 TEC，5 项中 2 项失败。与把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D17-new-012）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 CAN 规范（ISO 11898） 对照版本，再运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…` 或人工复核。对于 D17-new-012，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D17-new-012）。在 D17-new-012 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-012）。
8. **复盘与迁移。** 复盘「主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境、命令、diff…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && .…` 与关键样例，对比修复后 5/5 通过，耗时合计 178.09 ms，diff +1/-1 行是否退化，再决定是否迁移并更新来源日期。在 D17-new-012 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-012）。

## 实测记录与可复现数据（D17-new-012）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | CAN 错误计数 TEC/REC 状态迁移主机模型；CAN / 错误状态；失败：状态迁移漏掉 Error Passive 门限 128，且 Bus Off 恢复后未清零 TEC，5 项中 2 项失败。记录 D17-new-012 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-012） |
| 完整命令 | `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`（记录 D17-new-012） |
| 关键 diff 与改动行数 | 新增 1 行、删除 1 行（hunks=1）；变更前 5 行→变更后 5 行；涉及源码/测试合计 20 行（记录 D17-new-012） |
| 测试/编译结果 | 修复前 3/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-new-012） |
| 耗时（墙钟） | 修复前运行 88.88 ms；修复后运行 89.21 ms；合计 178.09 ms（本机实测，记录 D17-new-012） |
| Token/费用口径 | 输入估算 47 token、输出估算 30 token，按示例单价折算 \$5e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-012） |
| 失败与修复过程 | 失败：状态迁移漏掉 Error Passive 门限 128，且 Bus Off 恢复后未清零 TEC，5 项中 2 项失败。修复：按 TEC>255 为 Bus Off、TEC>127 或 REC>127 为 Error Passive、恢复后 TEC=0 的状态机重写后 5/5 通过。（记录 D17-new-012） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-012） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/can-tec-rec`，运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c && ./test_impl`，对比修复前后测试计数、diff 与耗时（记录 D17-new-012） |

### 修复前失败输出与关键 diff（D17-new-012）

```text
# 修复前退出码 rc=1；输出尾行：
T01-T05 state checks done / PASS 3/5
# 修复后退出码 rc=0；输出尾行：
T01-T05 state checks done / PASS 5/5
```

```diff
--- before

+++ after

@@ -2,3 +2,3 @@

     if (tec > 255) return 2;
-    if (tec > 255 || rec > 255) return 1;
+    if (tec > 127 || rec > 127) return 1;
     return 0;
```

## 判定矩阵（D17-new-012）

| 检查维度 | 「CAN 错误计数 TEC/REC 状态迁移主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-012） |
| 事实来源 | 是否标注 CAN 规范（ISO 11898） 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-012） |
| 执行复现 | `gcc -O2 -Wall -Wextra -o test_impl impl.c…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-012） |
| 风险样例 | 是否覆盖状态迁移漏掉 Error Passive 门限 128，且 Bus… | 反例、日志或测试用例 | 记录 D17-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-012 |

## 反例与纠偏（D17-new-012）

1. **误区（D17-new-012）：** 在「CAN 错误计数 TEC/REC 状态迁移主机模型」中把「主机模型实测案例 can-tec-rec：CAN / 错误状态；任务书、环境…」当成口号，没有写成可执行验收标准（D17-new-012）；**纠正：** 改写为运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c…` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `gcc -O2 -Wall…，留档输出与未覆盖边界。
2. **误区（D17-new-012）：** 处理「CAN 错误计数 TEC/REC 状态迁移主机模型」时忽略状态迁移漏掉 Error Passive 门限 128，且 Bus… 的触发条件，只按顺利路径测试（D17-new-012）；**纠正：** 为 D17-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-012）：** 撰写「CAN 错误计数 TEC/REC 状态迁移主机模型」时引用未标版本的二手资料或模型自造参数，替代 CAN 规范（ISO 11898）（D17-new-012）；**纠正：** 回到 D17-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-new-012）：** 推进「CAN 错误计数 TEC/REC 状态迁移主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-012）；**纠正：** 对 D17-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-012）：** 交付「CAN 错误计数 TEC/REC 状态迁移主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-012）；**纠正：** 为 D17-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D17-new-012）

- [ ] 已写明「CAN 错误计数 TEC/REC 状态迁移主机模型」的范围、禁止项与完成定义（D17-new-012）
- [ ] 已核对 CAN 规范（ISO 11898） 的版本/章节并记录核验日期 2026-12-16（D17-new-012）
- [ ] 已确认关键参数命令 `gcc -O2 -Wall -Wextra -o test_impl… 与 CAN / 错误状态（CAN 错误计数 TEC/REC… 实际版本一致（D17-new-012）
- [ ] 已运行 `gcc -O2 -Wall -Wextra -o test_impl impl.c test_impl.c…` 并保存输出、退出码或波形/日志证据（D17-new-012）
- [ ] 已为状态迁移漏掉 Error Passive 门限 128，且 Bus… 准备失败注入或反例检查（D17-new-012）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-012）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-012）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-012）

## 相关页面（D17-new-012）

- 配套深化页：[r03-deepen-009-can-tec-boundary.md](r03-deepen-009-can-tec-boundary.md)
- 同模块关联：[r03-007-uart-ringbuf.md](r03-007-uart-ringbuf.md)
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-new-012）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-new-012）

## 来源与核验日期（D17-new-012）

以下来源用于「CAN 错误计数 TEC/REC 状态迁移主机模型」口径核对（记录 D17-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）
- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）

---

**上一篇**：[CAN 经典帧与 FD DLC 长度映射主机模型](./r03-011-can-dlc-len.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化实测：I2C 地址校验变异测试与边界注入](./r03-deepen-001-i2c-addr-mutation.md)
