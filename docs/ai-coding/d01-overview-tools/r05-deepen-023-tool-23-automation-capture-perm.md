---
title: "深化：Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕 Zed 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务联网任务 HardFault/竞态/栈溢出调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-023-tool-23-automation.md"
fact_card: true
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Zed 定价 · https://zed.dev/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱

「深化：Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「Zed（联网任务 HardFault/竞态/栈溢出场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-023）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `Ctrl+Cmd+? 打开命令面板`，通过标准为「核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824）。

## 场景锚点与输入事实：深化：Zed 自动化脚本与批处理评估…（D01-deepen-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Zed（联网任务 HardFault/竞态/栈溢出场景） · 记录 D01-deepen-023 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕 Zed 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务联网任务 HardFault/竞态/栈溢出调试 · 记录 D01-deepen-023 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D01-deepen-023 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D01-deepen-023 |
| 主验证命令 | `Ctrl+Cmd+? 打开命令面板` · 记录 D01-deepen-023 |
| 验收指标 | 核验 Zed 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-023 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D01-deepen-023 |

## 协议字段与现象速查：深化：Zed 自动化脚本与批处理评估…（D01-deepen-023）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D01-deepen-023） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-023 的版本、链接与复查周期 |

## 可核验事实清单（D01-deepen-023）

- **事实 1：** 工具身份：Zed 属于高性能协作编辑器 + AI 代理，厂商 Zed Industries，适用版本 2026-12 当前稳定版（D01-deepen-023）
- **事实 2：** 计费事实：编辑器免费开源（GPL-3.0/AGPL 等以仓库为准）；Zed Pro 约 20 美元/月、Business 按席位，AI 用量按 token/额度计，以官网为准。（D01-deepen-023）
- **事实 3：** 许可事实：编辑器核心开源（GPL-3.0/AGPL-3.0 等，zed-industries/zed 仓库为准）；AI 服务为商业订阅。（D01-deepen-023）
- **事实 4：** 数据条款：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed 托管时受隐私条款约束，可选零留存端点。（D01-deepen-023）
- **事实 5：** 上下文限制：上下文来自项目文件、@ 引用、编辑缓冲与终端；Agent 面板支持多模型切换，受模型窗口限制。（D01-deepen-023）
- **事实 6：** 平台与模型：macOS、Linux（Windows 支持持续完善）；支持 Anthropic、OpenAI、Google、Ollama 与 OpenAI 兼容端点。（D01-deepen-023）
- **事实 7：** 命令示例：`Ctrl+Cmd+? 打开命令面板；Agent 面板用 Cmd+?；项目规则存于 .rules 或 .zed/settings.json；zed . 打开目录。`（D01-deepen-023）
- **事实 8：** 权限与沙箱：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（D01-deepen-023）
- **事实 9：** 补充能力与网络调试映射：支持 Edit Prediction、Agent Panel、上下文服务器（/file、/terminal、/diagnostics）与 MCP；可配置不同 profile 的模型。；本页角度抓包/串口命令审批与沙箱，场景联网任务 HardFault/竞态/栈溢出（D01-deepen-023）
- **事实 10：** 官方来源：Zed 文档 https://zed.dev/docs/；核验日期 2026-12-16（D01-deepen-023）

## 问题背景与适用边界：深化：Zed 自动化脚本与批处理评估…（D01-deepen-023）

本页 D01-deepen-023 处理「深化：Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱」，对象锁定为 Zed（联网任务 HardFault/竞态/栈溢出场景），方法以抓包/串口命令审批与沙箱为主线，先固定种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824）。（记录 S3253-8660/1） 事实依据来自 Zed 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S3253-8660/2）

检查 D01-deepen-023 时不要漏掉：按最小权限配置规则/沙箱并测试越界；把它对应到编号 S3253-8660 的命令输出。在 D01-deepen-023 的核查（编号 S3253-8660）中，工具身份：Zed 属于高性能协作编辑器 + AI 代理，厂商 Zed Industries，适用版本 2026-12 当前稳定版（D01-deepen-023）。对 D01-deepen-023 而言，许可事实：编辑器核心开源（GPL-3.0/AGPL-3.0 等，zed-industries/zed 仓库为准）；AI 服务为商业订阅。（D01-deepen-023），这是后续判定与回归的依据（S3253-8660）。

在联网任务 HardFault/竞态/栈溢出任务里，数据条款：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed 托管时受隐私条款约束，可选零留存端点。（D01-deepen-023），随后用 D01-deepen-023/S3253-8660 的记录对照预期。在执行记录中补充：平台与模型：macOS、Linux（Windows 支持持续完善）；支持 Anthropic、OpenAI、Google、Ollama 与 OpenAI 兼容端点。（D01-deepen-023），并由 D01-deepen-023 的验收清单核对（S3253-8660）。示例值核对行（D01-deepen-023 / S3253-8660）：21 B、CRC16=0x5625、-48 dBm、退避 8 s、token 773/493、费用 USD 0.000824。

每条结论都对应 Zed 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D01-deepen-023）。（记录 S3253-8660/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类联网任务 HardFault/竞态/栈溢出故障先读本页清单避免重复踩坑。（记录 S3253-8660/4）

具体到 D01-deepen-023：权限与沙箱：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（D01-deepen-023）。在联网任务 HardFault/竞态/栈溢出任务里，官方来源：Zed 文档 https://zed.dev/docs/；核验日期 2026-12-16（D01-deepen-023），随后用 D01-deepen-023/S3253-8660 的记录对照预期。本页证据要求写明：Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace，并据此记录 S3253-8660。本页 D01-deepen-023 的种子算例（S3253-8660）：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（USD 0.000824）。

页面 D01-deepen-023 面向需要交付结果的读者：核心是 Zed（联网任务 HardFault/竞态/栈溢出场景） 的抓包/串口命令审批与沙箱，参数按任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 核对，种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824）。（记录 S3253-8660/5） 对 D01-deepen-023 的预算口径（S3253-8660）：输入 773 token、输出 493 token、折算 USD 0.000824；伴随 0x5625/21 B/-48 dBm/8 s 的复算参数。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱」）。（记录 S3253-8660/6）

现场记录要点：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计；填写时附上 D01-deepen-023 与编号 S3253-8660。面向联网任务 HardFault/竞态/栈溢出，典型故障现象：任务卡死但看门狗未触发；若偏差超阈值，按 D01-deepen-023 的步骤回退（S3253-8660）。现场核对项（D01-deepen-023）：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.，同时保留 S3253-8660 的原始输出。

## 落地步骤要点（8 条）（D01-deepen-023）

1. **范围与完成定义。** 处理「深化：Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱」时先固定完成定义：以 `Ctrl+Cmd+? 打开命令面板` 复跑并满足「核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Zed（联网任务 HardFault/竞态/栈溢出场景），不顺手修改无关模块。记录 D01-deepen-023：对象 Zed（联网任务 HardFault/竞态/栈溢出场景），方法抓包/串口命令审批与沙箱，验收命令 `Ctrl+Cmd+? 打开命令面板`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Zed 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-23-automation-capture-perm，来源锚点 Zed 文档，算例/预算种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824） 仅用于说明计算口径。核验口径 D01-deepen-023：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-deepen-023：先执行 `Ctrl+Cmd+? 打开命令面板` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-deepen-023）：核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。；次级风险：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…。两者都应写成反例/失败注入并加入回归集。反例记录（D01-deepen-023）：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。；次级风险支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D01-deepen-023）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-deepen-023）：下次重跑 `Ctrl+Cmd+? 打开命令面板`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D01-deepen-023）

以下命令按联网任务 HardFault/竞态/栈溢出与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-023）（补充：见「深化：Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱」）。

```bash
Ctrl+Cmd+? 打开命令面板
Agent 面板用 Cmd+?
项目规则存于 .rules 或 .zed/settings.json
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
# 证据保存与校验：种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824）
sha256sum evidence_D01-deepen-023.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-023）

```json
{
  "tool": "Zed",
  "version": "2026-12 当前稳定版",
  "aspect": "抓包/串口命令审批与沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。",
  "data_terms": "支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed 托管时受隐私条款约束，可选零留存端点。",
  "limit": "上下文来自项目文件、@ 引用、编辑缓冲与终端；Agent 面板支持多模型切换，受模型窗口限制。"
}
```

## 风险与证据矩阵（D01-deepen-023）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Zed 自动化脚本与批处理评估…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：Zed 自动化脚本与批处理评估…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：Zed 自动化脚本与批处理评估…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：Zed 自动化脚本与批处理评估…」核对：核验 Zed 官方价格/版本/许可/数据条款（2026-12-16） | 是否满足「核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `Ctrl+Cmd+? 打开命令面板` 输出/日志 | 通过 / 需复核（D01-deepen-023） |
| 检查维度 5 | 「深化：Zed 自动化脚本与批处理评估…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `Ctrl+Cmd+? 打开命令面板` 输出/日志 | 通过 / 需复核（D01-deepen-023） |

## 成本与时间口径（D01-deepen-023）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 773 token / 输出约 493 token | 按示例单价折算 USD 0.000824；种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 21 B，CRC16=0x5625 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-023 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-deepen-023）

- **误区 1：** 把「Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-023）。纠正：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…（记录 D01-deepen-023）。
- **误区 2：** 未核对版本与来源就引用参数：Zed 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D01-deepen-023）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D01-deepen-023）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连…，必须保留失败输出与 diff（D01-deepen-023）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-023）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3253 示例：帧长 21 B、CRC16=0x5625、RSSI -48 dBm、退避 8 s、输入约 773 token/输出约 493 token（示例单价折算 USD 0.000824） 仅作口径说明，上板需仪器与环境记录（D01-deepen-023）。纠正：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（记录 D01-deepen-023）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-023）。纠正：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…（记录 D01-deepen-023）。

## 交付前自查（D01-deepen-023）

- [ ] 核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-023）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-023）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-023）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-023）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-023）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-023）
- [ ] 已保存 `Ctrl+Cmd+? 打开命令面板` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-023）
- [ ] 已核对 Zed 文档的适用版本/章节并标注来源（D01-deepen-023）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-023）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-023）

## 关联页面（D01-deepen-023）

- 基础页：[r05-023-tool-23-automation.md](r05-023-tool-23-automation.md)
- 同模块关联：[r05-deepen-008-tool-08-cross-tool-automation.md](r05-deepen-008-tool-08-cross-tool-automation.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-deepen-023）

以下来源用于「深化：Zed 自动化脚本与批处理评估：从官方来源到无线项目验收—…」 口径核对（记录 D01-deepen-023），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-023）
- Zed 定价：[https://zed.dev/pricing](https://zed.dev/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-023）
- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-023）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-023）

---

**上一篇**：[JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网](./r05-deepen-022-tool-22-weaknet-stress-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向联网固件团队的 Neovim AI 插件（avante.nvim / CodeComp](./r05-deepen-024-tool-24-handoff-mcp-perm.md)
