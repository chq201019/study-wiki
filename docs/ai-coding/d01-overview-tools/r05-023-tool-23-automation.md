---
title: "Zed 自动化脚本与批处理评估：从官方来源到无线项目验收"
description: "核验 Zed 在自动化脚本与批处理上的事实与边界，并映射到联网任务 HardFault/竞态/栈溢出调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Zed 定价 · https://zed.dev/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Zed 自动化脚本与批处理评估：从官方来源到无线项目验收

「Zed 自动化脚本与批处理评估：从官方来源到无线项目验收」不假设读者已记住手册细节，因此把对象「Zed（联网任务 HardFault/竞态/栈溢出场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-023）。本页按自动化脚本与批处理组织：验收命令为 `Ctrl+Cmd+? 打开命令面板`，通过标准为「核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804）。

## 事实速查与参数表：Zed 自动化脚本与批处理评估…（D01-new-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Zed（联网任务 HardFault/竞态/栈溢出场景） · 记录 D01-new-023 |
| 主题焦点 | 核验 Zed 在自动化脚本与批处理上的事实与边界，并映射到联网任务 HardFault/竞态/栈溢出调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16） · 记录 D01-new-023 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D01-new-023 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D01-new-023 |
| 主验证命令 | `Ctrl+Cmd+? 打开命令面板` · 记录 D01-new-023 |
| 验收指标 | 核验 Zed 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-023 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D01-new-023 |

## 协议参数与错误码速查：Zed 自动化脚本与批处理评估…（D01-new-023）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D01-new-023） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-023 的版本、链接与复查周期 |

## 本页事实清单（D01-new-023）

- **事实 1：** 工具身份：Zed 属于高性能协作编辑器 + AI 代理，厂商 Zed Industries，适用版本 2026-12 当前稳定版（D01-new-023）
- **事实 2：** 计费事实：编辑器免费开源（GPL-3.0/AGPL 等以仓库为准）；Zed Pro 约 20 美元/月、Business 按席位，AI 用量按 token/额度计，以官网为准。（D01-new-023）
- **事实 3：** 许可事实：编辑器核心开源（GPL-3.0/AGPL-3.0 等，zed-industries/zed 仓库为准）；AI 服务为商业订阅。（D01-new-023）
- **事实 4：** 数据条款：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed 托管时受隐私条款约束，可选零留存端点。（D01-new-023）
- **事实 5：** 上下文限制：上下文来自项目文件、@ 引用、编辑缓冲与终端；Agent 面板支持多模型切换，受模型窗口限制。（D01-new-023）
- **事实 6：** 平台与模型：macOS、Linux（Windows 支持持续完善）；支持 Anthropic、OpenAI、Google、Ollama 与 OpenAI 兼容端点。（D01-new-023）
- **事实 7：** 命令示例：`Ctrl+Cmd+? 打开命令面板；Agent 面板用 Cmd+?；项目规则存于 .rules 或 .zed/settings.json；zed . 打开目录。`（D01-new-023）
- **事实 8：** 权限与沙箱：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（D01-new-023）
- **事实 9：** 补充能力与网络调试映射：支持 Edit Prediction、Agent Panel、上下文服务器（/file、/terminal、/diagnostics）与 MCP；可配置不同 profile 的模型。；本页角度自动化脚本与批处理，场景联网任务 HardFault/竞态/栈溢出（D01-new-023）
- **事实 10：** 官方来源：Zed 文档 https://zed.dev/docs/；核验日期 2026-12-16（D01-new-023）

## 场景拆解与适用边界：Zed 自动化脚本与批处理评估…（D01-new-023）

把「Zed 自动化脚本与批处理评估：从官方来源到无线项目验收」当作一次可复跑的小工程（D01-new-023）：对象 Zed（联网任务 HardFault/竞态/栈溢出场景），关键约束任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，并用自动化脚本与批处理固定变量。（记录 S3240-3526/1） 关键参数包括任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，寄存器/协议字段涉及 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S3240-3526/2）

将典型故障现象：栈溢出覆盖相邻任务列为 D01-new-023 的必填证据（编号 S3240-3526）。现场核对项（D01-new-023）：日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033，同时保留 S3240-3526 的原始输出。在 D01-new-023 的核查（编号 S3240-3526）中，Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。

执行自动化脚本与批处理时注意：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…；最终由 D01-new-023 的清单核验（S3240-3526）。结合自动化脚本与批处理，把工具默认权限当最小授权，未审查外发与记录；若与预期不符，按 S3240-3526 回到原始证据定位（D01-new-023）。对 D01-new-023 的预算口径（S3240-3526）：输入 760 token、输出 480 token、折算 USD 0.000804；伴随 0x2828/8 B/-90 dBm/1 s 的复算参数。

团队复用时把本页的检查清单和模板放入联网任务 HardFault/竞态/栈溢出的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「Zed 自动化脚本与批处理评估：从官方来源到无线项目验收」）。（记录 S3240-3526/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S3240-3526/4）

现场记录要点：规则文件/配置与当前版本字段一致；填写时附上 D01-new-023 与编号 S3240-3526。结合自动化脚本与批处理，抓包/日志输出脱敏且不含 token 或密码；若与预期不符，按 S3240-3526 回到原始证据定位（D01-new-023）。工作底稿里应保留这一条：按最小权限配置规则/沙箱并测试越界（D01-new-023 / S3240-3526）。编号 S3240-3526（D01-new-023）的算例条件：CRC16=0x2828，帧长 8 B，信号 -90 dBm，重试退避 1 s，预算 760+480 token（USD 0.000804）。

本页 D01-new-023 的讨论边界限定在 Zed（联网任务 HardFault/竞态/栈溢出场景）：不做无关 refactor，只围绕自动化脚本与批处理收集可验证证据，种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804）。（记录 S3240-3526/5） 记录 D01-new-023/S3240-3526 的示例参数：8 B 帧、0x2828 校验、-90 dBm、1 s 退避、760/480 token（USD 0.000804）。最终交付包含：证据包、命令记录、种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804） 的预算说明、风险清单与验收签字。（记录 S3240-3526/6）

围绕 D01-new-023，工具身份：Zed 属于高性能协作编辑器 + AI 代理，厂商 Zed Industries，适用版本 2026-12 当前稳定版（D01-new-023）；该条对应记录编号 S3240-3526。另一条可核验信息：许可事实：编辑器核心开源（GPL-3.0/AGPL-3.0 等，zed-industries/zed 仓库为准）；AI 服务为商业订阅。（D01-new-023）；它决定联网任务 HardFault/竞态/栈溢出的排错顺序与回退点（D01-new-023 / S3240-3526）（补充：见「Zed 自动化脚本与批处理评估：从官方来源到无线项目验收」）。把以下内容写入 D01-new-023 的复现记录：上下文限制：上下文来自项目文件、@ 引用、编辑缓冲与终端；Agent 面板支持多模型切换，受模型窗口限制。（D01-new-023）（S3240-3526）。

## 核心操作要点（8 条）（D01-new-023）

1. **范围与完成定义。** 「Zed 自动化脚本与批处理评估：从官方来源到无线项目验收」的第一约束是边界：对象 Zed（联网任务 HardFault/竞态/栈溢出场景），方法自动化脚本与批处理，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-new-023：对象 Zed（联网任务 HardFault/竞态/栈溢出场景），方法自动化脚本与批处理，验收命令 `Ctrl+Cmd+? 打开命令面板`。
2. **输入证据与上下文。** 把 Zed 文档的适用版本、章节与本地 `Ctrl+Cmd+? 打开命令面板` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-23-automation，来源锚点 Zed 文档，算例/预算种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-new-023：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-new-023：先执行 `Ctrl+Cmd+? 打开命令面板` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-new-023）：核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。；次级风险：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…。两者都应写成反例/失败注入并加入回归集。反例记录（D01-new-023）：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。；次级风险支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804） 记录。边界记录（D01-new-023）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `Ctrl+Cmd+? 打开命令面板` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-new-023）：下次重跑 `Ctrl+Cmd+? 打开命令面板`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D01-new-023）

以下命令按联网任务 HardFault/竞态/栈溢出与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-023）（补充：见「Zed 自动化脚本与批处理评估：从官方来源到无线项目验收」）。

```bash
Ctrl+Cmd+? 打开命令面板
Agent 面板用 Cmd+?
项目规则存于 .rules 或 .zed/settings.json
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
# 证据保存与校验：种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804）
sha256sum evidence_D01-new-023.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-023）

```json
{
  "tool": "Zed",
  "version": "2026-12 当前稳定版",
  "aspect": "自动化脚本与批处理",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。",
  "data_terms": "支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed 托管时受隐私条款约束，可选零留存端点。",
  "limit": "上下文来自项目文件、@ 引用、编辑缓冲与终端；Agent 面板支持多模型切换，受模型窗口限制。"
}
```

## 判定矩阵与证据（D01-new-023）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Zed 自动化脚本与批处理评估：从官方来源到无线项目…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「Zed 自动化脚本与批处理评估：从官方来源到无线项目…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「Zed 自动化脚本与批处理评估：从官方来源到无线项目…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「Zed 自动化脚本与批处理评估：从官方来源到无线项目…」核对：核验 Zed 官方价格/版本/许可/数据条款（2026-12-16） | 是否满足「核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `Ctrl+Cmd+? 打开命令面板` 输出/日志 | 通过 / 需复核（D01-new-023） |
| 检查维度 5 | 「Zed 自动化脚本与批处理评估：从官方来源到无线项目…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `Ctrl+Cmd+? 打开命令面板` 输出/日志 | 通过 / 需复核（D01-new-023） |

## 预算、重试与时间口径（D01-new-023）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 760 token / 输出约 480 token | 按示例单价折算 USD 0.000804；种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -90 dBm，帧长 8 B，CRC16=0x2828 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-023 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-new-023）

- **误区 1：** 把「Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-023）。纠正：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…（记录 D01-new-023）。
- **误区 2：** 未核对版本与来源就引用参数：Zed 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D01-new-023）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D01-new-023）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连…，必须保留失败输出与 diff（D01-new-023）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-023）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3240 示例：帧长 8 B、CRC16=0x2828、RSSI -90 dBm、退避 1 s、输入约 760 token/输出约 480 token（示例单价折算 USD 0.000804） 仅作口径说明，上板需仪器与环境记录（D01-new-023）。纠正：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（记录 D01-new-023）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-023）。纠正：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…（记录 D01-new-023）。

## 验收核对表（D01-new-023）

- [ ] 核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-023）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-023）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-023）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-023）
- [ ] 命令可复制复跑并记录退出码（D01-new-023）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-023）
- [ ] 已保存 `Ctrl+Cmd+? 打开命令面板` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-023）
- [ ] 已核对 Zed 文档的适用版本/章节并标注来源（D01-new-023）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-023）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-023）

## 延伸阅读（D01-new-023）

- 配套深化页：[r05-deepen-023-tool-23-automation-capture-perm.md](r05-deepen-023-tool-23-automation-capture-perm.md)
- 同模块关联：[r05-010-tool-10-weaknet-stress.md](r05-010-tool-10-weaknet-stress.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-new-023）

以下来源用于「Zed 自动化脚本与批处理评估：从官方来源到无线项目验收」 口径核对（记录 D01-new-023），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-023）
- Zed 定价：[https://zed.dev/pricing](https://zed.dev/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-023）
- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-023）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-023）

---

**上一篇**：[JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）](./r05-022-tool-22-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向联网固件团队的 Neovim AI 插件（avante.nvim / CodeCompani](./r05-024-tool-24-handoff.md)
