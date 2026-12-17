---
title: "core dump 与 GDB 回溯证据包"
description: "采集 core、bt full、寄存器与反汇编片段，要求符号表与编译选项可复现（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r02", "AI 辅助调试", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# core dump 与 GDB 回溯证据包

围绕「core dump 与 GDB 回溯证据包」，下面给出一套可直接复用的输入、示例、核对表与验收口径，核心焦点是「采集 core、bt full、寄存器与反汇编片段，要求符号表与编译选项可复现」。 本页锚点：CS/CLK/MOSI/MISO（或 IO0–IO3）与 3.3 V 供电…；SPI 时钟 ≤ 40…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读出 JEDEC ID、擦除-写入-回读 4 KB 图案、掉电…」为准（核验日期 2026-12-16）（记录 D05-new-002）。

## 场景锚点与输入事实

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 SPI Flash / STM32G4 QUADSPI / RP2040 QSPI（SPI Flash 读写与擦写寿命） · 记录 D05-new-002 |
| 主题焦点 | 采集 core、bt full、寄存器与反汇编片段，要求符号表与编译选项可复现 · 记录 D05-new-002 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO（或 IO0–IO3）与 3.3 V 供电…；SPI 时钟 ≤ 40 MHz（按器件规格），页编程最大 256 B，扇区擦除 4 KB… · 记录 D05-new-002 |
| 寄存器/事实/环境 | SPI_CMD/ADDR/DIN/DOUT、QSPI_CR/AR/DLR（STM32G4）、SPI_SSPCR0/DR（RP2040）、FLASH_CTRL · 记录 D05-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-new-002 |
| 验收指标 | 读出 JEDEC ID、擦除-写入-回读 4 KB 图案、掉电/写保护注入，检查 ECC… 可重复执行且输出/证据归档 · 记录 D05-new-002 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D05-new-002 |

## 八个关键结论

1. **目标与边界。** 「core dump 与 GDB 回溯证据包」的目标不是堆更多技巧，而是让「采集 core、bt full、寄存器与反汇编片段，要求符号表与编译选项可复现」变成可检查、可复现、可交付的流程，范围限定在 core dump 与 GDB 回溯证据包 的落地流程…。 本页的适用对象为 ESP32-S3 SPI Flash / STM32G4…，先对照 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价… 确认前提，再决定采用哪条命令或模板（记录 D05-new-002）。 若过程涉及 未按扇区先擦后写、4 字节地址模式未切换导致高地址回卷… 或 采集 core、bt full、寄存器与反汇编片段…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 为「core dump 与 GDB 回溯证据包」收集证据时优先给路径、章节号与版本：ESP-IDF 文档 为主来源，SPI_CMD/ADDR/DIN/DOUT、QSPI_CR/AR… 作为核对字段。 与本页无关的内容如 无关的整仓粘贴、未裁剪长日志与历史会话寒暄 应裁剪或摘要成带路径的索引；长材料只保留与「采集 core、bt full、寄存器与反汇编片段…」直接相关的片段。 这些输入共同服务于 ESP32-S3 SPI Flash / STM32G4…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D05-new-002）。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO（或 IO0–IO3）与 3.3 V 供电…；SPI 时钟 ≤ 40… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D05-new-002）。 在本页场景下，先确认 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO（或 IO0–IO3）与 3.3 V… 的数字或条款（记录 D05-new-002）。 把「采集 core、bt full、寄存器与反汇编片段…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「core dump 与 GDB 回溯证据包」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「core dump 与 GDB 回溯证据包」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「core dump 与 GDB 回溯证据包…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 验收证据必须覆盖 读出 JEDEC ID、擦除-写入-回读 4 KB 图案、掉电/写保护注入，检查…：读出 JEDEC ID、擦除-写入-回读 4 KB 图案、掉电/写保护注入，检查 ECC…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D05-new-002）。 复验时对照 读出 JEDEC ID、擦除-写入-回读 4 KB 图案、掉电/写保护注入，检查 ECC……；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D05-new-002）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「core dump 与 GDB 回溯证据包」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「core dump 与 GDB 回溯证据包」中最容易踩的坑是 未按扇区先擦后写、4 字节地址模式未切换导致高地址回卷…；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 采集 core、bt full、寄存器与反汇编片段… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「core dump 与 GDB 回溯证据包」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「core dump 与 GDB 回溯证据包」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D05-new-002）。 成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D05-new-002）。
8. **复盘与迁移。** 将本页的 diff、命令输出、测试结果/日志与来源记录（S… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D05-new-002）。 跨工具或跨版本迁移前，把「采集 core、bt full、寄存器与反汇编片段…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「core dump 与 GDB 回溯证据包…」时直接复用而不是重新摸索。

## 可执行示例与命令模板

```bash
# 调试最小闭环：core dump 与 GDB 回溯证据包（R02 D05-002）
# 1) 记录环境与现象（不要粘贴整份日志）
uname -a; git rev-parse --short HEAD; git diff --stat && idf.py set-target esp32s3 && idf.py build
# 2) 建立最小复现并运行失败用例
idf.py set-target esp32s3 && idf.py build > /tmp/r02_d05_002.before.log 2>&1; echo "before_rc=$?"
# 3) 收集关键证据：首个错误、时间戳窗口、相关寄存器/堆栈/调用栈
grep -n -m 20 -E "ERROR|FAIL|HardFault|panic|timeout" /tmp/r02_d05_002.before.log || true
# 4) 修复后复验并对比 diff
idf.py set-target esp32s3 && idf.py build > /tmp/r02_d05_002.after.log 2>&1; echo "after_rc=$?"
# 目标证据：读出 JEDEC ID、擦除-写入-回读 4 KB 图案、掉电/写保护注入，检查 ECC……
```

- 以上命令/模板针对 ESP32-S3 SPI Flash / STM32G4…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D05-new-002）。
- 执行顺序建议（记录 D05-new-002）：先核对 ESP-IDF 文档 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D05-new-002）。

## 判定矩阵

| 检查维度 | 「core dump 与 GDB 回溯证据包」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 未按扇区先擦后写、4 字节地址模式未切换导致… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反例与纠偏

1. **误区：** 在「core dump 与 GDB 回溯证据包」中把「采集 core、bt full、寄存器与反汇编片段…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读出 JEDEC ID、擦除-写入-回读 4 KB 图案、掉电…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「core dump 与 GDB 回溯证据包」时忽略 未按扇区先擦后写、4 字节地址模式未切换导致高地址回… 的触发条件，只按顺利路径测试；**纠正：** 为「core dump 与 GDB 回溯证据包」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「core dump 与 GDB 回溯证据包」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF 文档；**纠正：** 回到「core dump 与 GDB 回溯证据包」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「core dump 与 GDB 回溯证据包」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「core dump 与 GDB 回溯证据包」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「core dump 与 GDB 回溯证据包」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 SPI Flash /…）；**纠正：** 为「core dump 与 GDB 回溯证据包」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单

- [ ] 已写明「core dump 与 GDB 回溯证据包」的范围、禁止项与完成定义
- [ ] 已核对「core dump 与 GDB 回溯证据包」所用 ESP-IDF 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「core dump 与 GDB 回溯证据包」关键参数 CS/CLK/MOSI/MISO（或… 与 ESP32-S3 SPI Flash / STM32G4 QUADSPI / RP2040 QSPI（SPI Flash 读写与擦写寿命） 实际版本一致
- [ ] 已运行「core dump 与 GDB 回溯证据包」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「core dump 与 GDB 回溯证据包」的 未按扇区先擦后写、4 字节地址模式未切换导致… 准备失败注入或反例检查
- [ ] 已确认「core dump 与 GDB 回溯证据包」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「core dump 与 GDB 回溯证据包」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「core dump 与 GDB 回溯证据包」与相关 R02 页面互链并在团队模板/记录中归档

## 相关页面

- R02 配套深化页：[r02-deepen-002-core-dump-gdb-measured.md](r02-deepen-002-core-dump-gdb-measured.md)
- 同模块关联：[r02-005-hardfault-triage.md](r02-005-hardfault-triage.md)
- 跨模块阅读 D07：[r02-001-diff-review-order.md](../d07-ai-code-review/r02-001-diff-review-order.md)（记录 D05-new-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D05-new-002）

## 来源与核验日期

以下来源用于「core dump 与 GDB 回溯证据包」口径核对（记录 D05-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-002）


---

## 第 2 层 R05 深化说明（AI 辅助调试 · D05-inplace-004）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「core dump 与 GDB 回溯证据包」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「联网任务 HardFault/竞态/栈溢出 场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表…」追加 10 条可核验事实、8 条新要点、Core Dump 与回溯分析 模板、反例与检查清单，并与 [R05 对应页](r05-103-core-dump-rtos-net-crash.md) 双向互链。

「core dump 与 GDB 回溯证据包」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-inplace-004）。 本页按 Core Dump 与回溯分析 组织：验收命令为 `idf.py monitor`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「core dump 与 GDB 回溯证据包」）。」，核验日期 2026-12-16；算例口径 种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837）。

### 工程锚点表：core dump 与 GDB…（D05-inplace-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D05-inplace-004 |
| 主题焦点 | 联网任务 HardFault/竞态/栈溢出 场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）；在既有页「core dump 与… · 记录 D05-inplace-004 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D05-inplace-004 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D05-inplace-004 |
| 主验证命令 | `idf.py monitor` · 记录 D05-inplace-004 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。 · 记录 D05-inplace-004 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D05-inplace-004 |

### 协议参数与错误码速查：core dump 与 GDB 回溯证据包（D05-inplace-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D05-inplace-004） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-inplace-004 的版本、链接与复查周期 |

### 核验事实列表（D05-inplace-004）

- **事实 1：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D05-inplace-004）
- **事实 2：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D05-inplace-004）
- **事实 3：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-inplace-004）
- **事实 4：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D05-inplace-004）
- **事实 5：** ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add()，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-inplace-004）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-inplace-004）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-inplace-004）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-inplace-004）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-inplace-004）
- **事实 10：** 种子 5076 示例：帧长 44 B、CRC16=0xE994、RSSI -56 dBm、退避 2 s、输入约 1196 token/输出约 396 token（示例单价折算 USD 0.000834）（D05-inplace-004）

### 对象拆解与边界（D05-inplace-004）

「core dump 与 GDB 回溯证据包」（D05-inplace-004）不假设读者记住手册细节，先把 联网任务 HardFault/竞态/栈溢出 的寄存器/协议字段与 Core Dump 与回溯分析 的观测点放到同一证据目录。（记录 S5076-3543/1） 如果 ESP-IDF Fatal Errors 文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S5076-3543/2）

围绕 D05-inplace-004，addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-inplace-004）；该条对应记录编号 S5076-3543。 在 D05-inplace-004 的核查（编号 S5076-3543）中，任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程。 具体到 D05-inplace-004：panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs。

面向 联网任务 HardFault/竞态/栈溢出 的交叉验证：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计，与 S5076-3543 对应的日志/抓包时间窗一并归档（D05-inplace-004）。 面向 联网任务 HardFault/竞态/栈溢出，典型故障现象：任务卡死但看门狗未触发；若偏差超阈值，按 D05-inplace-004 的步骤回退（S5076-3543）。 记录 D05-inplace-004/S5076-3543 的示例参数：70 B 帧、0x6676 校验、-57 dBm、4 s 退避、1582/302 token（USD 0.000837）。

操作时先读 ESP-IDF Fatal Errors 文档 的版本与章节，再对照本地 `idf.py monitor` 输出；若结果不符，回到 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 检查配置差异（补充：见「core dump 与 GDB 回溯证据包」）。（记录 S5076-3543/3） 验收以「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「core dump 与 GDB 回溯证据包」）。（记录 S5076-3543/4）

本页证据要求写明：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.，并据此记录 S5076-3543。 在 联网任务 HardFault/竞态/栈溢出 任务里，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260，随后用 D05-inplace-004/S5076-3543 的记录对照预期。 具体到 D05-inplace-004：ISR 中调用非 FromISR API 或优先级配置错误。 本页 D05-inplace-004 的种子算例（S5076-3543）：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（USD 0.000837）。

页面 D05-inplace-004 以 联网任务 HardFault/竞态/栈溢出 为中心，不做范围外改动；主线 Core Dump 与回溯分析，种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837）。（记录 S5076-3543/5） 记录 D05-inplace-004/S5076-3543 的示例参数：70 B 帧、0x6676 校验、-57 dBm、4 s 退避、1582/302 token（USD 0.000837）。 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 联网任务 HardFault/竞态/栈溢出 故障先读本页清单避免重复踩坑（补充：见「core dump 与 GDB 回溯证据包」）。（记录 S5076-3543/6）

围绕 D05-inplace-004，用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单；该条对应记录编号 S5076-3543。 从风险控制角度，确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯；在 D05-inplace-004 中把它写成失败注入或回归用例（S5076-3543）。 现场记录要点：修复后用同一压力用例回归并确认不再产生新的 coredump；填写时附上 D05-inplace-004 与编号 S5076-3543。

### 关键要点（8 条）（D05-inplace-004）

1. **范围与完成定义。** 处理「core dump 与 GDB 回溯证据包」时先固定完成定义：以 `idf.py monitor` 复跑并满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。」，改动范围限定在 联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。 记录 D05-inplace-004：对象 联网任务 HardFault/竞态/栈溢出，方法 Core Dump 与回溯分析，验收命令 `idf.py monitor`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档 的适用版本、章节与本地 `idf.py monitor` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 core-dump-rtos-net-crash，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D05-inplace-004：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D05-inplace-004：先执行 `idf.py monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D05-inplace-004）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D05-inplace-004）：网络回调中阻塞/递归导致栈溢出；次级风险 ISR 中调用非 FromISR API 或优先级配置错误。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837） 记录。 边界记录（D05-inplace-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D05-inplace-004）：下次重跑 `idf.py monitor`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-inplace-004）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 Core Dump 与回溯分析 的路径改写后执行，输出与版本需保存到证据目录（记录 D05-inplace-004）（补充：见「core dump 与 GDB 回溯证据包」）。

```bash
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
arm-none-eabi-addr2line -pfiaC -e build/app.elf 0x0800abcd
gdb-multiarch -ex 'target remote :3333' -ex 'bt full' build/app.elf
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837）
sha256sum evidence_D05-inplace-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-inplace-004）

```text
# 观测点：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计
# 假设 1：网络回调中阻塞/递归导致栈溢出
# 假设 2：ISR 中调用非 FromISR API 或优先级配置错误
# 预期日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.
# 注入/回退：把任务栈减半 → 采集证据 → 恢复环境
# 判定：24 h 压力测试 0 HardFault
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 记录与判定表（D05-inplace-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「core dump 与 GDB 回溯证据包」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「core dump 与 GDB 回溯证据包」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「core dump 与 GDB 回溯证据包」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「core dump 与 GDB 回溯证据包」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-inplace-004） |
| 检查维度 5 | 「core dump 与 GDB 回溯证据包」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-inplace-004） |

## 时间窗口与预算（D05-inplace-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1582 token / 输出约 302 token | 按示例单价折算 USD 0.000837；种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 70 B，CRC16=0x6676 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-inplace-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 典型失败与修正（D05-inplace-004）

- **误区 1：** 把「网络回调中阻塞/递归导致栈溢出」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-inplace-004）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-inplace-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D05-inplace-004）。 纠正：socket 多线程并发读写未加锁（记录 D05-inplace-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 ISR 中调用非 FromISR API 或优先级配置错误，必须保留失败输出与 diff（D05-inplace-004）。 纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-inplace-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5462 示例：帧长 70 B、CRC16=0x6676、RSSI -57 dBm、退避 4 s、输入约 1582 token/输出约 302 token（示例单价折算 USD 0.000837） 仅作口径说明，上板需仪器与环境记录（D05-inplace-004）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D05-inplace-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-inplace-004）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-inplace-004）。

### 验收核对表（D05-inplace-004）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-inplace-004）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-inplace-004）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-inplace-004）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-inplace-004）
- [ ] 24 h 压力测试 0 HardFault（D05-inplace-004）
- [ ] 所有任务水线 ≥25%（D05-inplace-004）
- [ ] 已保存 `idf.py monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D05-inplace-004）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D05-inplace-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-inplace-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-inplace-004）

### 关联阅读（D05-inplace-004）

- R05 对应新增页：[r05-103-core-dump-rtos-net-crash.md](r05-103-core-dump-rtos-net-crash.md)
- 同模块关联：[r01-008-logs-uart.md](r01-008-logs-uart.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

### 来源与核验日期（D05-inplace-004）

以下来源用于「core dump 与 GDB 回溯证据包」R05 原位补充的口径核对（记录 D05-inplace-004），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-004）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-004）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-004）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-004）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-004）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-004）
