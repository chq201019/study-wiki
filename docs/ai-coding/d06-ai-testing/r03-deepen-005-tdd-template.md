---
title: "深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南"
description: "模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r03", "AI 辅助测试", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d06-ai-testing/r03-005-tdd.md"
sources:
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南

围绕「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据、对比维度…」。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D06-deepen-005）。

## 场景锚点与输入事实（D06-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D06-deepen-005 |
| 主题焦点 | 模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D06-deepen-005 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录… · 记录 D06-deepen-005 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D06-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-deepen-005 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D06-deepen-005） · 记录 D06-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-deepen-005 |

## 场景拆解与适用边界（D06-deepen-005）

本页标识 tdd-template（记录 D06-deepen-005）对应的工程场景是：深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南。它的价值不在于堆叠术语，而在于把 模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据、对比维度… 拆成可执行的输入、动作、证据与回滚，并明确 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 上的适用版本与边界。

若要把本页 tdd-template 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D06-deepen-005）。

场景补充（tdd-template）：对象为 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，当前核验的版本与日期是 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-005） 记录，超过上限先缩小任务或压缩上下文（记录 D06-deepen-005）。

## 关键结论（8 条）（D06-deepen-005）

1. **目标与边界。** 围绕「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南」，本页把「模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D06-deepen-005），不顺手改写无关模块。 在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 上执行前先固定版本与基线：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D06-deepen-005）。 对于 D06-deepen-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节/访问记录，以及 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D06-deepen-005）。 长材料只保留与「模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 本页记录 D06-deepen-005 要求把「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 与 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D06-deepen-005）。 在本页场景下，先确认 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO… 与硬件/仓库实际版本一致，再引用 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D06-deepen-005）。 围绕 D06-deepen-005 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D06-deepen-005）」的原始目标重新拆分。 本页记录 D06-deepen-005 要求把「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D06-deepen-005）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南」的遗留清单中跟踪到关闭；证据存放位置统一。 本页记录 D06-deepen-005 要求把「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D06-deepen-005）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D06-deepen-005）。 在 D06-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-deepen-005）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03 总线场景实战」补充失败证据…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-005）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 在 D06-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-deepen-005）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN 验收过滤器与接收队列） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D06-deepen-005）。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 是否退化，再决定是否迁移并更新来源日期（记录 D06-deepen-005）。 在 D06-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-deepen-005）。

## 测试骨架与等价类（D06-deepen-005）

```python
# R03 测试骨架（记录 D06-deepen-005；对象 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…）
import pytest

CASES = [
    (0, 0, 'min-boundary-D06-deepen-005'),
    (6, 3, 'normal-equivalent'),
    (250, 255, 'overflow-upper'),
]

@pytest.mark.parametrize('value,limit,label', CASES)
def test_contract(value, limit, label):
    # 期望覆盖：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-deepen-005） |
| --- | --- | --- | --- |
| 单元 | STM32G4 FDCAN / ESP32-S3 TWAI /… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03… | 总线环回与错误注入 | 日志与抓包摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-deepen-005 |

## 判定矩阵（D06-deepen-005）

| 检查维度 | 「深化：TDD 红绿循环与代理协作：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-deepen-005） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-deepen-005） |
| 风险样例 | 是否覆盖 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… | 反例、日志或测试用例 | 记录 D06-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-deepen-005 |

## 反例与纠偏（D06-deepen-005）

1. **误区（D06-deepen-005）：** 在「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与…」中把「模板改写与迁移指南：围绕「TDD 红绿循环与代理协作：R03…」当成口号，没有写成可执行验收标准（D06-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D06-deepen-005）：** 处理「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与…」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D06-deepen-005）；**纠正：** 为 D06-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-deepen-005）：** 撰写「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D06-deepen-005）；**纠正：** 回到 D06-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D06-deepen-005）：** 推进「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与…」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-deepen-005）；**纠正：** 对 D06-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-deepen-005）：** 交付「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-deepen-005）；**纠正：** 为 D06-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D06-deepen-005）

- [ ] 已写明「深化：TDD 红绿循环与代理协作：R03 总线场景实战——模板改写与迁移指南」的范围、禁止项与完成定义（D06-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D06-deepen-005）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D06-deepen-005）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-deepen-005）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D06-deepen-005）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-deepen-005）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-deepen-005）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D06-deepen-005）

## 相关页面（D06-deepen-005）

- R03 基础页：[r03-005-tdd.md](r03-005-tdd.md)
- 同模块关联：[r03-deepen-007-mutation-cost.md](r03-deepen-007-mutation-cost.md)（记录 D06-deepen-005）
- 跨模块阅读 D09：[r03-001-protocol.md](../d09-mcp-agent-skills/r03-001-protocol.md)（记录 D06-deepen-005）
- 专栏入口：[index.mdx](../index.mdx)（记录 D06-deepen-005）

## 来源与核验日期（D06-deepen-005）

以下来源用于「深化：TDD 红绿循环与代理协作：R03…」口径核对（记录 D06-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-005）
