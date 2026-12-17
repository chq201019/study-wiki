---
title: "深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录"
description: "实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r03", "AI 辅助重构与迁移", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d08-ai-refactoring/r03-004-legacy.md"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Rust 官方书 · https://doc.rust-lang.org/book/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cargo Book · https://doc.rust-lang.org/cargo/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录

围绕「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度…」。 本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D08-deepen-004）。

## 本页锚点与事实参数（D08-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D08-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D08-deepen-004 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录… · 记录 D08-deepen-004 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D08-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D08-deepen-004 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D08-deepen-004） · 记录 D08-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D08-deepen-004 |

## 场景拆解与适用边界（D08-deepen-004）

页面 legacy-measured（D08-deepen-004）讨论的主题是「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」。实际落地时，把 实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 UART 文档 的当前版本与日期。

团队复用时，把 legacy-measured 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送…、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D08-deepen-004），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上重复出现。

场景补充（legacy-measured）：对象为 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，当前核验的版本与日期是 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D08-deepen-004） 记录，超过上限先缩小任务或压缩上下文（记录 D08-deepen-004）。

## 核心要点（D08-deepen-004）

1. **目标与边界。** 处理「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」时先把「实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度…」的完成定义写清：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 对象是 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，所有结论都要落到 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D08-deepen-004）。 在 D08-deepen-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D08-deepen-004）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 UART 文档 的版本/章节/访问记录，以及 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D08-deepen-004）。 长材料只保留与「实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 对于 D08-deepen-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D08-deepen-004）。
3. **事实与参数。** 关键事实以 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D08-deepen-004）。 在本页场景下，先确认 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 与硬件/仓库实际版本一致，再引用 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D08-deepen-004）。 围绕 D08-deepen-004 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D08-deepen-004）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」的结果。 围绕 D08-deepen-004 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D08-deepen-004）。
5. **验证与证据。** 对「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」的验收要把 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART 转 RS-485 方向控制与超时）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」的遗留清单中跟踪到关闭；证据存放位置统一。 对于 D08-deepen-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D08-deepen-004）。
6. **风险与反例。** 风险侧重点检查 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D08-deepen-004）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D08-deepen-004）。 对于 D08-deepen-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D08-deepen-004）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D08-deepen-004）。 在 D08-deepen-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D08-deepen-004）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART 转 RS-485 方向控制与超时） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D08-deepen-004）。 跨工具或跨版本迁移前，把「实测数据与验证记录：围绕「遗留代码理解与依赖图：R03 总线场景实战」补充失败证据、对比维度…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 本页记录 D08-deepen-004 要求把「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 重构拆步与回滚（D08-deepen-004）

```bash
# R03 重构保护网（记录 D08-deepen-004）
git switch -c refactor/r03-004
# 1) 基线验证并保存黄金输出：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…
idf.py set-target esp32s3 && idf.py build | tee /tmp/r03_D08-deepen-004.baseline.log
# 2) 每次只做一个等价变换并立即复验
# git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 失败时回滚到上一可复现提交，保留失败日志
# git reset --hard HEAD~1
```

| 阶段 | 允许改动 | 退出条件 | 回滚方式（D08-deepen-004） |
| --- | --- | --- | --- |
| 抽取接口 | 只移动代码不改行为 | 基线测试全绿 | git reset --hard HEAD~1 |
| 替换实现 | 一次一个调用点 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断… | 保留开关与旧实现（D08-deepen-004） |
| 清理旧代码 | 删除无引用路径 | diff 最小且文档同步 | 回滚到清理前提交 |

## 对照表与判定矩阵（D08-deepen-004）

| 检查维度 | 「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D08-deepen-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D08-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D08-deepen-004） |
| 风险样例 | 是否覆盖 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 反例、日志或测试用例 | 记录 D08-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D08-deepen-004 |

## 常见误区与纠正（D08-deepen-004）

1. **误区（D08-deepen-004）：** 在「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记…」中把「实测数据与验证记录：围绕「遗留代码理解与依赖图：R03…」当成口号，没有写成可执行验收标准（D08-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D08-deepen-004）：** 处理「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记…」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D08-deepen-004）；**纠正：** 为 D08-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D08-deepen-004）：** 撰写「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D08-deepen-004）；**纠正：** 回到 D08-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D08-deepen-004）：** 推进「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记…」时放任范围扩张、密钥进入上下文或无关文件被改写（D08-deepen-004）；**纠正：** 对 D08-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D08-deepen-004）：** 交付「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D08-deepen-004）；**纠正：** 为 D08-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D08-deepen-004）

- [ ] 已写明「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验证记录」的范围、禁止项与完成定义（D08-deepen-004）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D08-deepen-004）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D08-deepen-004）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D08-deepen-004）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D08-deepen-004）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D08-deepen-004）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D08-deepen-004）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D08-deepen-004）

## 延伸阅读（D08-deepen-004）

- R03 基础页：[r03-004-legacy.md](r03-004-legacy.md)
- 同模块关联：[r03-deepen-006-test-net-checklist.md](r03-deepen-006-test-net-checklist.md)（记录 D08-deepen-004）
- 跨模块阅读 D11：[r03-001-params.md](../d11-model-selection/r03-001-params.md)（记录 D08-deepen-004）
- 专栏入口：[index.mdx](../index.mdx)（记录 D08-deepen-004）

## 资料来源与核验（D08-deepen-004）

以下来源用于「深化：遗留代码理解与依赖图：R03 总线场景实战——实测数据与验…」口径核对（记录 D08-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- Rust 官方书：[https://doc.rust-lang.org/book/](https://doc.rust-lang.org/book/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- Cargo Book：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
