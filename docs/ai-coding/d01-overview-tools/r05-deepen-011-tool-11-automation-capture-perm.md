---
title: "深化：Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕 Kilo Code 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务联网任务 HardFault/竞态/栈溢出调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-011-tool-11-automation.md"
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流——抓包/串口命令审批与沙箱

「深化：Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「Kilo Code（联网任务 HardFault/竞态/栈溢出场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-011）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `VS Code 侧栏打开 Kilo Code`，通过标准为「核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649）。

## 输入与约束锚点：深化：Kilo Code 选型速查…（D01-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（联网任务 HardFault/竞态/栈溢出场景） · 记录 D01-deepen-011 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕 Kilo Code 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务联网任务 HardFault/竞态/栈溢出调试 · 记录 D01-deepen-011 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D01-deepen-011 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D01-deepen-011 |
| 主验证命令 | `VS Code 侧栏打开 Kilo Code` · 记录 D01-deepen-011 |
| 验收指标 | 核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-011 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D01-deepen-011 |

## 协议参数与错误码速查：深化：Kilo Code 选型速查…（D01-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D01-deepen-011） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-011 的版本、链接与复查周期 |

## 数据与来源事实（D01-deepen-011）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D01-deepen-011）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。（D01-deepen-011）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。（D01-deepen-011）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。（D01-deepen-011）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制。（D01-deepen-011）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）。（D01-deepen-011）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。`（D01-deepen-011）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。（D01-deepen-011）
- **事实 9：** 补充能力与网络调试映射：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则。；本页角度抓包/串口命令审批与沙箱，场景联网任务 HardFault/竞态/栈溢出（D01-deepen-011）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D01-deepen-011）

## 对象拆解与边界：深化：Kilo Code 选型速查…（D01-deepen-011）

D01-deepen-011 记录的对象为 Kilo Code（联网任务 HardFault/竞态/栈溢出场景），主验证命令 `VS Code 侧栏打开 Kilo Code`；本文用抓包/串口命令审批与沙箱组织事实、操作与反例，种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649）。（记录 S2089-7469/1） 团队复用时把本页的检查清单和模板放入联网任务 HardFault/竞态/栈溢出的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S2089-7469/2）

在 D01-deepen-011 的证据表中补一行：panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs（编号 S2089-7469）。检查 D01-deepen-011 时不要漏掉：典型故障现象：HardFault 随机出现（网络负载高时）；把它对应到编号 S2089-7469 的命令输出。在 D01-deepen-011 的证据表中补一行：典型故障现象：栈溢出覆盖相邻任务（编号 S2089-7469）。

从风险控制角度，日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.；在 D01-deepen-011 中把它写成失败注入或回归用例（S2089-7469）。从联网任务 HardFault/竞态/栈溢出的观测点出发，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260；D01-deepen-011 的复跑结果记入 S2089-7469。编号 S2089-7469（D01-deepen-011）的算例条件：CRC16=0x0559，帧长 57 B，信号 -94 dBm，重试退避 16 s，预算 1009+289 token（USD 0.000649）。

事实依据来自 Kilo Code 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S2089-7469/3） 完成后把本页 D01-deepen-011 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2089-7469/4）

对 D01-deepen-011 的验收而言，扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key…；核对通过后登记 S2089-7469。结合抓包/串口命令审批与沙箱，把工具默认权限当最小授权，未审查外发与记录；若与预期不符，按 S2089-7469 回到原始证据定位（D01-deepen-011）。工作底稿里应保留这一条：规则文件/配置与当前版本字段一致（D01-deepen-011 / S2089-7469）（补充：见「深化：Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流——抓包/串口命令审批与沙箱」）。对 D01-deepen-011 的预算口径（S2089-7469）：输入 1009 token、输出 289 token、折算 USD 0.000649；伴随 0x0559/57 B/-94 dBm/16 s 的复算参数。

围绕「深化：Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流——抓包/串口命令审批与沙箱」（记录 D01-deepen-011），工程对象是 Kilo Code（联网任务 HardFault/竞态/栈溢出场景），本轮用抓包/串口命令审批与沙箱把现象、证据与验收拆成可复跑步骤，种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649）。（记录 S2089-7469/5） 本页 S2089-7469 复算样例：0x0559（CRC16）、57 B 载荷、-94 dBm、16 s、1009/289 token、USD 0.000649，记录于 D01-deepen-011。遗留项须写清影响范围、临时绕过方式与到期复查日；D01-deepen-011 记录不得只留结论。（记录 S2089-7469/6）

把以下内容写入 D01-deepen-011 的复现记录：抓包/日志输出脱敏且不含 token 或密码（S2089-7469）。在执行记录中补充：按最小权限配置规则/沙箱并测试越界，并由 D01-deepen-011 的验收清单核对（S2089-7469）。将工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D01-deepen-011） 列为 D01-deepen-011 的必填证据（编号 S2089-7469）。

## 实践要点速览（8 条）（D01-deepen-011）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `VS Code 侧栏打开 Kilo Code` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-deepen-011：对象 Kilo Code（联网任务 HardFault/竞态/栈溢出场景），方法抓包/串口命令审批与沙箱，验收命令 `VS Code 侧栏打开 Kilo Code`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-11-automation-capture-perm，来源锚点 Kilo Code 文档，算例/预算种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649）。
3. **事实参数与口径。** 引用官方来源 Kilo Code 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-deepen-011：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `VS Code 侧栏打开 Kilo Code` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-deepen-011：先执行 `VS Code 侧栏打开 Kilo Code` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `VS Code 侧栏打开 Kilo Code` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-deepen-011）：核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-deepen-011）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D01-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `VS Code 侧栏打开 Kilo Code` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-deepen-011）：下次重跑 `VS Code 侧栏打开 Kilo Code`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D01-deepen-011）

以下命令按联网任务 HardFault/竞态/栈溢出与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-011）（补充：见「深化：Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流——抓包/串口命令审批与沙箱」）。

```bash
VS Code 侧栏打开 Kilo Code
斜杠命令 /init、/new、/modes
设置中配置 provider key 与自定义模式。
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
# 证据保存与校验：种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649）
sha256sum evidence_D01-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-011）

```json
{
  "tool": "Kilo Code",
  "version": "2026-12 当前版本",
  "aspect": "抓包/串口命令审批与沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。",
  "data_terms": "扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。",
  "limit": "支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制。"
}
```

## 记录与判定表（D01-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Kilo Code 选型速查…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：Kilo Code 选型速查…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：Kilo Code 选型速查…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：Kilo Code 选型速查…」核对：核验 Kilo Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `VS Code 侧栏打开 Kilo Code` 输出/日志 | 通过 / 需复核（D01-deepen-011） |
| 检查维度 5 | 「深化：Kilo Code 选型速查…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `VS Code 侧栏打开 Kilo Code` 输出/日志 | 通过 / 需复核（D01-deepen-011） |

## 预算与权限边界表（D01-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1009 token / 输出约 289 token | 按示例单价折算 USD 0.000649；种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -94 dBm，帧长 57 B，CRC16=0x0559 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-deepen-011）

- **误区 1：** 把「按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-011）。纠正：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key…（记录 D01-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：Kilo Code 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D01-deepen-011）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D01-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖扩展将请求发往所选 provider 或 Kilo 网关…，必须保留失败输出与 diff（D01-deepen-011）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2089 示例：帧长 57 B、CRC16=0x0559、RSSI -94 dBm、退避 16 s、输入约 1009 token/输出约 289 token（示例单价折算 USD 0.000649） 仅作口径说明，上板需仪器与环境记录（D01-deepen-011）。纠正：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。（记录 D01-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-011）。纠正：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key…（记录 D01-deepen-011）。

## 放行检查（D01-deepen-011）

- [ ] 核验 Kilo Code 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-011）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-011）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-011）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-011）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-011）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-011）
- [ ] 已保存 `VS Code 侧栏打开 Kilo Code` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-011）
- [ ] 已核对 Kilo Code 文档的适用版本/章节并标注来源（D01-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-011）

## 参考与互链（D01-deepen-011）

- 基础页：[r05-011-tool-11-automation.md](r05-011-tool-11-automation.md)
- 同模块关联：[r05-deepen-023-tool-23-automation-capture-perm.md](r05-deepen-023-tool-23-automation-capture-perm.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-deepen-011）

以下来源用于「深化：Kilo Code 选型速查：自动化脚本与批处理与协议调试…」 口径核对（记录 D01-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）
- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）

---

**上一篇**：[面向联网固件团队的 Roo Code 弱网与并发压测核对——网络出口、代理与离线回退](./r05-deepen-010-tool-10-weaknet-stress-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP](./r05-deepen-012-tool-12-handoff-mcp-perm.md)
