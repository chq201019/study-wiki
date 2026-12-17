---
title: "深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r03", "幻觉与事实核验", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d14-hallucination-verification/r03-006-dual-model.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel 文档 · https://docs.kernel.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁

本页从工程落地角度处理「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁」，重点是把「检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度…」变成可验证的动作、参数与证据，覆盖 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 /…。 本页锚点：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…」为准（核验日期 2026-12-16，记录 D14-deepen-006）。

## 输入与约束锚点（D14-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN（CAN FD… · 记录 D14-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-006 |
| 关键参数/锚点 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐…；记录… · 记录 D14-deepen-006 |
| 寄存器/事实/环境 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON…；手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3… · 记录 D14-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-deepen-006 |
| 验收指标 | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节（D14-deepen-006） · 记录 D14-deepen-006 |
| 适用版本/核验日期 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-deepen-006 |

## 场景拆解与适用边界（D14-deepen-006）

本页标识 dual-model-checklist（记录 D14-deepen-006）对应的工程场景是：深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁。它的价值不在于堆叠术语，而在于把 检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度… 拆成可执行的输入、动作、证据与回滚，并明确 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上的适用版本与边界。

若要把本页 dual-model-checklist 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC… 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D14-deepen-006）。

记录 D14-deepen-006 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 dual-model-checklist。

## 核心结论（D14-deepen-006）

1. **目标与边界。** 处理「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁」时先把「检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度…」的完成定义写清：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，先对照 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）… 确认前提，再决定采用哪条命令、模板或规格（记录 D14-deepen-006）。 在 D14-deepen-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
2. **输入与上下文。** 上下文从 STM32G4 参考手册 RM0440 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D14-deepen-006）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁」的每次判断都能回溯到原始证据。 本页记录 D14-deepen-006 要求把「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 关键事实以 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D14-deepen-006）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D14-deepen-006。 对于 D14-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D14-deepen-006）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN FD 位时序与仲裁段/数据段切换 的规格、任务拆解、实现与验收证据（D14-deepen-006）」的原始目标重新拆分。 对于 D14-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D14-deepen-006）。
5. **验证与证据。** 验收证据必须覆盖 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D14-deepen-006）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D14-deepen-006）。 对于 D14-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D14-deepen-006）。
6. **风险与反例。** 最常见失误是把 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC/SSP 当成小问题跳过，结果在 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D14-deepen-006）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度…」补一条回归用例。 对于 D14-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D14-deepen-006）。
7. **权限、合规与成本。** 执行「检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-006）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 本页记录 D14-deepen-006 要求把「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN FD 位时序与仲裁段/数据段切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D14-deepen-006）。 跨工具或跨版本迁移前，把「检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 本页记录 D14-deepen-006 要求把「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 事实核验记录与验证阶梯（D14-deepen-006）

```yaml
# R03 事实核验记录（记录 D14-deepen-006）
claim: "检查清单与验收门禁：围绕「双模型复核与差异分析：R03 总线场景实战」补充失败证据、对比维度…"
sources:
  - name: "STM32G4 参考手册 RM0440"
    verified_at: "2026-12-16"
    version_section: "STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-deepen-006） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-deepen-006 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 记录与判定表（D14-deepen-006）

| 检查维度 | 「深化：双模型复核与差异分析：R03 总线场景实战——检查清单…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-deepen-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-deepen-006） |
| 风险样例 | 是否覆盖 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%… | 反例、日志或测试用例 | 记录 D14-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-deepen-006 |

## 误区对照（D14-deepen-006）

1. **误区（D14-deepen-006）：** 在「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门…」中把「检查清单与验收门禁：围绕「双模型复核与差异分析：R03…」当成口号，没有写成可执行验收标准（D14-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配…，留档输出与未覆盖边界。
2. **误区（D14-deepen-006）：** 处理「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门…」时忽略 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 的触发条件，只按顺利路径测试（D14-deepen-006）；**纠正：** 为 D14-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-deepen-006）：** 撰写「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D14-deepen-006）；**纠正：** 回到 D14-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D14-deepen-006）：** 推进「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门…」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-deepen-006）；**纠正：** 对 D14-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-deepen-006）：** 交付「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-deepen-006）；**纠正：** 为 D14-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D14-deepen-006）

- [ ] 已写明「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验收门禁」的范围、禁止项与完成定义（D14-deepen-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D14-deepen-006）
- [ ] 已确认关键参数 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如… 与 STM32G4 FDCAN / ESP32-S3 外接 CAN FD… 实际版本一致（D14-deepen-006）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-deepen-006）
- [ ] 已为 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 准备失败注入或反例检查（D14-deepen-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-deepen-006）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-deepen-006）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D14-deepen-006）

## 延伸阅读（D14-deepen-006）

- R03 基础页：[r03-006-dual-model.md](r03-006-dual-model.md)
- 同模块关联：[r03-deepen-005-ladder-template.md](r03-deepen-005-ladder-template.md)（记录 D14-deepen-006）
- 跨模块阅读 D17：[r03-001-i2c-address-rw.md](../d17-case-studies/r03-001-i2c-address-rw.md)（记录 D14-deepen-006）
- 专栏入口：[index.mdx](../index.mdx)（记录 D14-deepen-006）

## 来源（D14-deepen-006）

以下来源用于「深化：双模型复核与差异分析：R03 总线场景实战——检查清单与验…」口径核对（记录 D14-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）
- Linux Kernel 文档：[https://docs.kernel.org/](https://docs.kernel.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-006）
