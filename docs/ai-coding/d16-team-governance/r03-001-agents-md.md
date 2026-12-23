---
title: "AGENTS.md 与项目规则：总线场景实战"
description: "写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AGENTS.md 与项目规则：总线场景实战

把「AGENTS.md 与项目规则：总线场景实战」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零…」为准（核验日期 2026-12-16，记录 D16-new-001）。

## 本页锚点与事实参数（D16-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） · 记录 D16-new-001 |
| 主题焦点 | 写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D16-new-001 |
| 关键参数/锚点 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…；记录… · 记录 D16-new-001 |
| 寄存器/事实/环境 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR…；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4… · 记录 D16-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-new-001 |
| 验收指标 | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节（D16-new-001） · 记录 D16-new-001 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节；核验日期 2026-12-16（D16-new-001）；核验日期：2026-12-16 · 记录 D16-new-001 |

## 场景拆解与适用边界（D16-new-001）

本页标识 agents-md（记录 D16-new-001）对应的工程场景是：AGENTS.md 与项目规则：总线场景实战。它的价值不在于堆叠术语，而在于把写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收（ESP32-S3 /… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 上的适用版本与边界。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D16-new-001）。对 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 而言，特别要检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D16-new-001）。

对 agents-md 的后续维护：关注 ESP-IDF ESP32-S3 UART 文档的版本更新与条款变化，定期检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D16-new-001）。

## 核心要点（D16-new-001）

1. **目标与边界。** 处理「AGENTS.md 与项目规则：总线场景实战」时先把「写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收…」的完成定义写清：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。在 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 上执行前先固定版本与基线：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D16-new-001）。围绕 D16-new-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D16-new-001）。
2. **输入与上下文。** 为「AGENTS.md 与项目规则：总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档为主来源，ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR… 作为核对字段与反例来源。长材料只保留与「写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。本页记录 D16-new-001 要求把「AGENTS.md 与项目规则：总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 关键事实以 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D16-new-001）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D16-new-001。本页记录 D16-new-001 要求把「AGENTS.md 与项目规则：总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D16-new-001）。围绕 D16-new-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D16-new-001）。
5. **验证与证据。** 验收证据必须覆盖环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节…：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D16-new-001）。复验时对照验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D16-new-001）。在 D16-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
6. **风险与反例。** 在「AGENTS.md 与项目规则：总线场景实战」中最容易踩的坑是 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死、环形缓冲满覆盖未读数据；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收…」补一条回归用例。对于 D16-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D16-new-001）。
7. **权限、合规与成本。** 执行「写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA 与环形缓冲接收…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D16-new-001）。本页记录 D16-new-001 要求把「AGENTS.md 与项目规则：总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D16-new-001）。本页结论只适用于已核验的 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D16-new-001）。对于 D16-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D16-new-001）。

## 团队规则、所有权与门禁（D16-new-001）

```yaml
#  团队规则示例（记录 D16-new-001）
project_rules:
  agents_md:
    - "先读规格与官方来源，再改代码；一次只改一个目标"
    - "禁止提交密钥、生成二进制与越界重构"
  ownership:
    hardware_drivers: ["@firmware-owner", "@reviewer-2"]
    ci_config: ["@infra-owner"]
  gates:
    - name: build_and_test
      command: "idf.py set-target esp32s3 && idf.py build"
      on_failure: block_merge
    - name: secret_scan
      fail_on_findings: true
    - name: evidence_check
      require: [command_output, diff_summary, risk_review]
  review_sla_hours: {24 + p['idx'] % 24}
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-new-001） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-new-001 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-new-001 |

## 对照表与判定矩阵（D16-new-001）

| 检查维度 | 「AGENTS.md 与项目规则：总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-new-001） |
| 风险样例 | 是否覆盖 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE… | 反例、日志或测试用例 | 记录 D16-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-new-001 |

## 常见误区与纠正（D16-new-001）

1. **误区（D16-new-001）：** 在「AGENTS.md 与项目规则：总线场景实战」中把「写清结构、构建、测试、边界与禁止项并被工具读取；围绕 UART DMA…」当成口号，没有写成可执行验收标准（D16-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…，留档输出与未覆盖边界。
2. **误区（D16-new-001）：** 处理「AGENTS.md 与项目规则：总线场景实战」时忽略 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 的触发条件，只按顺利路径测试（D16-new-001）；**纠正：** 为 D16-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-new-001）：** 撰写「AGENTS.md 与项目规则：总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D16-new-001）；**纠正：** 回到 D16-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D16-new-001）：** 推进「AGENTS.md 与项目规则：总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-new-001）；**纠正：** 对 D16-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-new-001）：** 交付「AGENTS.md 与项目规则：总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-new-001）；**纠正：** 为 D16-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D16-new-001）

- [ ] 已写明「AGENTS.md 与项目规则：总线场景实战」的范围、禁止项与完成定义（D16-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档的版本/章节并记录核验日期 2026-12-16（D16-new-001）
- [ ] 已确认关键参数 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1… 与 ESP32-S3 / STM32G4 / RP2040（UART… 实际版本一致（D16-new-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-new-001）
- [ ] 已为 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 准备失败注入或反例检查（D16-new-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-new-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-new-001）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D16-new-001）

## 延伸阅读（D16-new-001）

- 配套深化页：[r03-deepen-001-agents-md-failure.md](r03-deepen-001-agents-md-failure.md)
- 同模块关联：[r03-006-metrics.md](r03-006-metrics.md)（记录 D16-new-001）
- 跨模块阅读 D19：[r03-001-benchmark.md](../d19-evaluation-improvement/r03-001-benchmark.md)（记录 D16-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D16-new-001）

## 资料来源与核验（D16-new-001）

以下来源用于「AGENTS.md 与项目规则：总线场景实战」口径核对（记录 D16-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）

---

**上一篇**：[治理评审与规则迭代——团队落地与评审清单](./r02-deepen-010-governance-review-team-rollout.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[任务拆分与交接格式：总线场景实战](./r03-002-handoff.md)
