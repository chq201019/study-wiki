---
title: "JSON-RPC 消息与错误码：R03 总线场景实战"
description: "核对请求 id、方法名、参数与标准错误码；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r03", "MCP/工具调用/Agent/Skills", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全指南 · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# JSON-RPC 消息与错误码：R03 总线场景实战

把「JSON-RPC 消息与错误码：R03 总线场景实战」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D09-new-009）。

## 场景锚点与输入事实（D09-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D09-new-009 |
| 主题焦点 | 核对请求 id、方法名、参数与标准错误码；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D09-new-009 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D09-new-009 · 记录 D09-new-009 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D09-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-009 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D09-new-009） · 记录 D09-new-009 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-009 |

## 场景拆解与适用边界（D09-new-009）

页面 jsonrpc（D09-new-009）讨论的主题是「JSON-RPC 消息与错误码：R03 总线场景实战」。实际落地时，把 核对请求 id、方法名、参数与标准错误码；围绕 SPI Flash 指令与读写擦除（ESP32-S3 /… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 SPI Flash 文档 的当前版本与日期。

若要把本页 jsonrpc 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D09-new-009）。

记录 D09-new-009 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 核对请求 id、方法名、参数与标准错误码；围绕 SPI Flash 指令与读写擦除（ESP32-S3 /… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 jsonrpc。

## 关键结论（8 条）（D09-new-009）

1. **目标与边界。** 「JSON-RPC 消息与错误码：R03 总线场景实战」的目标不是堆叠术语，而是把「核对请求 id、方法名、参数与标准错误码；围绕 SPI Flash 指令与读写擦除…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D09-new-009）。 对于 D09-new-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
2. **输入与上下文。** 为「JSON-RPC 消息与错误码：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「JSON-RPC 消息与错误码：R03 总线场景实战」的每次判断都能回溯到原始证据。 在 D09-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D09-new-009）。
3. **事实与参数。** 本页涉及的事实字段包括 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 与 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D09-new-009）。 涉及 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的运行环境与版本前提（ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D09-new-009）。 在 D09-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D09-new-009）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「核对请求 id、方法名、参数与标准错误码；围绕 SPI Flash 指令与读写擦除…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「SPI Flash 指令与读写擦除 的规格、任务拆解、实现与验收证据（D09-new-009）」的原始目标重新拆分。 围绕 D09-new-009 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
5. **验证与证据。** 验收证据必须覆盖 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入…：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D09-new-009）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D09-new-009）。 在 D09-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D09-new-009）。
6. **风险与反例。** 最常见失误是把 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D09-new-009）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D09-new-009）。 本页记录 D09-new-009 要求把「JSON-RPC 消息与错误码：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「JSON-RPC 消息与错误码：R03 总线场景实战」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D09-new-009）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 在 D09-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D09-new-009）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI Flash 指令与读写擦除） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D09-new-009）。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D09-new-009）。 本页记录 D09-new-009 要求把「JSON-RPC 消息与错误码：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## MCP 配置与最小授权（D09-new-009）

```json
{
  "mcpServers": {
    "r03-bus-inspect-009": {
      "command": "python3",
      "args": ["mcp_bus_server.py", "--read-only", "--chip", "ESP32-S3 / STM32G4 /…"],
      "env": {"BUS_READONLY": "1"}
    }
  },
  "toolPolicy": {"allow": ["bus.read", "regs.get", "status.check"], "deny": ["regs.write", "flash.erase", "reset.hard"]},
  "verify": "idf.py set-target esp32s3 && idf.py build", "record": "D09-new-009"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-009） |
| --- | --- | --- | --- |
| bus.read | 只读 | chip, bus, address(7-bit) | 非法地址返回 E_INVALID_ARG |
| regs.get | 只读 | base, offset, width | 越界地址拒绝并记录 |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-009 |

## 判定矩阵（D09-new-009）

| 检查维度 | 「JSON-RPC 消息与错误码：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-009） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-009） |
| 风险样例 | 是否覆盖 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D09-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-009 |

## 反例与纠偏（D09-new-009）

1. **误区（D09-new-009）：** 在「JSON-RPC 消息与错误码：R03 总线场景实战」中把「核对请求 id、方法名、参数与标准错误码；围绕 SPI Flash…」当成口号，没有写成可执行验收标准（D09-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D09-new-009）：** 处理「JSON-RPC 消息与错误码：R03 总线场景实战」时忽略 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 的触发条件，只按顺利路径测试（D09-new-009）；**纠正：** 为 D09-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-009）：** 撰写「JSON-RPC 消息与错误码：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D09-new-009）；**纠正：** 回到 D09-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D09-new-009）：** 推进「JSON-RPC 消息与错误码：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-009）；**纠正：** 对 D09-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-009）：** 交付「JSON-RPC 消息与错误码：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-009）；**纠正：** 为 D09-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D09-new-009）

- [ ] 已写明「JSON-RPC 消息与错误码：R03 总线场景实战」的范围、禁止项与完成定义（D09-new-009）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D09-new-009）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D09-new-009）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-009）
- [ ] 已为 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 准备失败注入或反例检查（D09-new-009）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-009）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-009）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D09-new-009）

## 相关页面（D09-new-009）

- R03 配套深化页：[r03-deepen-009-jsonrpc-version.md](r03-deepen-009-jsonrpc-version.md)
- 同模块关联：[r03-005-multi-agent.md](r03-005-multi-agent.md)（记录 D09-new-009）
- 跨模块阅读 D12：[r03-001-token-budget.md](../d12-cost-quota/r03-001-token-budget.md)（记录 D09-new-009）
- 专栏入口：[index.mdx](../index.mdx)（记录 D09-new-009）

## 来源与核验日期（D09-new-009）

以下来源用于「JSON-RPC 消息与错误码：R03 总线场景实战」口径核对（记录 D09-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- MCP 安全指南：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
