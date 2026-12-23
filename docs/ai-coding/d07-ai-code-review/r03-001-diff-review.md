---
title: "diff 审查清单与范围控制：总线场景实战"
description: "逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# diff 审查清单与范围控制：总线场景实战

本页从工程落地角度处理「diff 审查清单与范围控制：总线场景实战」，重点是把「逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…。本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D07-new-001）。

## 事实锚点（D07-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D07-new-001 |
| 主题焦点 | 逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D07-new-001 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录 D07-new-001 · 记录 D07-new-001 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D07-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-new-001 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D07-new-001） · 记录 D07-new-001 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16（D07-new-001…；核验日期：2026-12-16 · 记录 D07-new-001 |

## 场景拆解与适用边界（D07-new-001）

本页标识 diff-review（记录 D07-new-001）对应的工程场景是：diff 审查清单与范围控制：总线场景实战。它的价值不在于堆叠术语，而在于把逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上的适用版本与边界。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时…。若出现 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送…，停止叠加补丁，回到最小复现并对照官方来源修正（编号 diff-review）。

场景补充（diff-review）：对象为 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，当前核验的版本与日期是 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D07-new-001） 记录，超过上限先缩小任务或压缩上下文（记录 D07-new-001）。

## 实践要点速览（D07-new-001）

1. **目标与边界。** 「diff 审查清单与范围控制：总线场景实战」的目标不是堆叠术语，而是把「逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时…」变成可复跑的动作、参数与证据，默认只改允许目录。对象是 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，所有结论都要落到 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D07-new-001）。本页记录 D07-new-001 要求把「diff 审查清单与范围控制：总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 UART 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D07-new-001）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时…」直接相关的片段。在 D07-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D07-new-001）。
3. **事实与参数。** 本页涉及的事实字段包括 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 与 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D07-new-001）。在本页场景下，先确认 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 与硬件/仓库实际版本一致，再引用 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D07-new-001）。本页记录 D07-new-001 要求把「diff 审查清单与范围控制：总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「UART 转 RS-485 方向控制与超时的规格、任务拆解、实现与验收证据（D07-new-001）」的原始目标重新拆分。本页记录 D07-new-001 要求把「diff 审查清单与范围控制：总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节…：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D07-new-001）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D07-new-001）。围绕 D07-new-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
6. **风险与反例。** 最常见失误是把 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D07-new-001）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时…」补一条回归用例。对于 D07-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D07-new-001）。
7. **权限、合规与成本。** 执行「逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D07-new-001）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。在 D07-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D07-new-001）。
8. **复盘与迁移。** 交付后在记录中写清「diff 审查清单与范围控制：总线场景实战」的适用边界、逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485 方向控制与超时… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D07-new-001）。对于 D07-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D07-new-001）。

## 审查证据与严重度判定（D07-new-001）

```diff
#  审查关注样例（记录 D07-new-001）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-new-001"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突… */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-new-001） |
| --- | --- | --- | --- |
| 阻断 | TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-new-001 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-new-001 |

## 核验对照表（D07-new-001）

| 检查维度 | 「diff 审查清单与范围控制：总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D07-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D07-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D07-new-001） |
| 风险样例 | 是否覆盖 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 反例、日志或测试用例 | 记录 D07-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D07-new-001 |

## 典型失败与纠正（D07-new-001）

1. **误区（D07-new-001）：** 在「diff 审查清单与范围控制：总线场景实战」中把「逐文件审查变更目的、边界、副作用与越界重构；围绕 UART 转 RS-485…」当成口号，没有写成可执行验收标准（D07-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D07-new-001）：** 处理「diff 审查清单与范围控制：总线场景实战」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D07-new-001）；**纠正：** 为 D07-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-new-001）：** 撰写「diff 审查清单与范围控制：总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D07-new-001）；**纠正：** 回到 D07-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D07-new-001）：** 推进「diff 审查清单与范围控制：总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-new-001）；**纠正：** 对 D07-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-new-001）：** 交付「diff 审查清单与范围控制：总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-new-001）；**纠正：** 为 D07-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D07-new-001）

- [ ] 已写明「diff 审查清单与范围控制：总线场景实战」的范围、禁止项与完成定义（D07-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档的版本/章节并记录核验日期 2026-12-16（D07-new-001）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D07-new-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-new-001）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D07-new-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-new-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-new-001）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D07-new-001）

## 延伸与互链（D07-new-001）

- 配套深化页：[r03-deepen-001-diff-review-failure.md](r03-deepen-001-diff-review-failure.md)
- 同模块关联：[r03-003-security.md](r03-003-security.md)
- 跨模块阅读 D10：[r03-001-chunking.md](../d10-knowledge-rag/r03-001-chunking.md)（记录 D07-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D07-new-001）

## 参考来源（D07-new-001）

以下来源用于「diff 审查清单与范围控制：总线场景实战」口径核对（记录 D07-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）

---

**上一篇**：[误报漏报治理与审查度量——实测数据与验证记录](./r02-deepen-010-false-positive-measured.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[语义与边界条件审查：总线场景实战](./r03-002-semantic.md)
