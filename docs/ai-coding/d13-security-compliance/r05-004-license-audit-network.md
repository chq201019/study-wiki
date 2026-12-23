---
title: " 专题：网络库/工具许可审计（RTOS 网络崩溃）"
description: "审计 MQTT/LwIP/TLS/BLE 等网络库与 AI 工具的许可证与商用限制；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：网络库/工具许可审计（RTOS 网络崩溃）

「 专题：网络库/工具许可审计（RTOS 网络崩溃）」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-new-004）。本页按网络库/工具许可审计组织：验收命令为 `pip-licenses --format=json > licenses.json`，通过标准为「SBOM 覆盖全部依赖」，核验日期 2026-12-16；算例口径种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666）。

## 本页信息卡：专题：网络库/工具许可审计…（D13-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D13-new-004 |
| 主题焦点 | 审计 MQTT/LwIP/TLS/BLE 等网络库与 AI 工具的许可证与商用限制；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D13-new-004 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D13-new-004 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D13-new-004 |
| 主验证命令 | `pip-licenses --format=json > licenses.json` · 记录 D13-new-004 |
| 验收指标 | SBOM 覆盖全部依赖 · 记录 D13-new-004 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D13-new-004 |

## 现场速查卡：专题：网络库/工具许可审计（RTOS…（D13-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D13-new-004） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-new-004 的版本、链接与复查周期 |

## 数据与来源事实（D13-new-004）

- **事实 1：** 核查许可证类型（MIT/Apache-2.0/BSD/GPL/LGPL/商业）与静态链接/再分发义务。（D13-new-004）
- **事实 2：** GPL/LGPL 与闭源固件静态链接有合规风险，需法务确认或替换。（D13-new-004）
- **事实 3：** AI 工具/模型权重许可需核对商用、修改、再分发与输出归属条款。（D13-new-004）
- **事实 4：** 生成 SBOM（组件/版本/许可证/来源）并随版本归档。（D13-new-004）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D13-new-004）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-new-004）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D13-new-004）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D13-new-004）
- **事实 9：** 审计 MQTT/LwIP/TLS/BLE 等网络库与 AI 工具的许可证与商用限制：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D13-new-004）
- **事实 10：** 种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666）（D13-new-004）

## 工程边界与上下文：专题：网络库/工具许可审计…（D13-new-004）

「 专题：网络库/工具许可审计（RTOS 网络崩溃）」（D13-new-004）不假设读者记住手册细节，先把联网任务 HardFault/竞态/栈溢出的寄存器/协议字段与网络库/工具许可审计的观测点放到同一证据目录。（记录 S3532-6265/1） 团队复用时把本页的检查清单和模板放入联网任务 HardFault/竞态/栈溢出的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S3532-6265/2）

复核清单第 D13-new-004 项：只查直接依赖不查传递依赖（编号 S3532-6265）。在 D13-new-004 的证据表中补一行：扫描依赖与工具清单生成 SBOM（编号 S3532-6265）。在 D13-new-004 的证据表中补一行：核查许可证类型（MIT/Apache-2.0/BSD/GPL/LGPL/商业）与静态链接/再分发义务。（D13-new-004）（编号 S3532-6265）。

结合网络库/工具许可审计，GPL/LGPL 与闭源固件静态链接有合规风险，需法务确认或替换。（D13-new-004）；若与预期不符，按 S3532-6265 回到原始证据定位（D13-new-004）。针对网络库/工具许可审计的落地：生成 SBOM（组件/版本/许可证/来源）并随版本归档。（D13-new-004）；把 D13-new-004 的判定结果写入 S3532-6265。对 D13-new-004 的预算口径（S3532-6265）：输入 1052 token、输出 292 token、折算 USD 0.000666；伴随 0xF60C/60 B/-52 dBm/4 s 的复算参数。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「 专题：网络库/工具许可审计（RTOS 网络崩溃）」）。（记录 S3532-6265/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S3532-6265/4）

对 D13-new-004 的验收而言，Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-new-004）；核对通过后登记 S3532-6265。执行网络库/工具许可审计时注意：FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D13-new-004）；最终由 D13-new-004 的清单核验（S3532-6265）。本页证据要求写明：种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666）（D13-new-004），并据此记录 S3532-6265。编号 S3532-6265（D13-new-004）的算例条件：CRC16=0xF60C，帧长 60 B，信号 -52 dBm，重试退避 4 s，预算 1052+292 token（USD 0.000666）。

本页 D13-new-004 的讨论边界限定在联网任务 HardFault/竞态/栈溢出：不做无关 refactor，只围绕网络库/工具许可审计收集可验证证据，种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666）。（记录 S3532-6265/5） 本页 S3532-6265 复算样例：0xF60C（CRC16）、60 B 载荷、-52 dBm、4 s、1052/292 token、USD 0.000666，记录于 D13-new-004。完成后把本页 D13-new-004 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S3532-6265/6）

现场记录要点：Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace；填写时附上 D13-new-004 与编号 S3532-6265。在执行记录中补充：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计，并由 D13-new-004 的验收清单核对（S3532-6265）。检查 D13-new-004 时不要漏掉：典型故障现象：任务卡死但看门狗未触发；把它对应到编号 S3532-6265 的命令输出。

## 落地步骤要点（8 条）（D13-new-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `pip-licenses --format=json > licenses.json` 的退出码/摘要，再决定是否修改配置或代码。记录 D13-new-004：对象联网任务 HardFault/竞态/栈溢出，方法网络库/工具许可审计，验收命令 `pip-licenses --format=json > licenses.json`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档的适用版本、章节与本地 `pip-licenses --format=json > licenses.json` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 license-audit-network，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666） 仅用于说明计算口径。核验口径 D13-new-004：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D13-new-004：先执行 `pip-licenses --format=json > licenses.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D13-new-004）：SBOM 覆盖全部依赖；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D13-new-004）：把 GPL 库静态链接进闭源固件；次级风险模型权重禁商用仍用于产品。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D13-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `pip-licenses --format=json > licenses.json` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D13-new-004）：下次重跑 `pip-licenses --format=json > licenses.json`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D13-new-004）

以下命令按联网任务 HardFault/竞态/栈溢出与网络库/工具许可审计的路径改写后执行，输出与版本需保存到证据目录（记录 D13-new-004）。

```bash
pip-licenses --format=json > licenses.json
licensee detect --json
grep -RniE 'GPL|AGPL|commercial|non-commercial' licenses.json | head
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666）
sha256sum evidence_D13-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-new-004）

```json
{
  "topic": "license-audit-network",
  "domain": "rtos-net-crash",
  "steps": [
    "扫描依赖与工具清单生成 SBOM。",
    "标注许可证与义务。"
  ],
  "checks": [
    "SBOM 覆盖全部依赖",
    "高风险许可已处置",
    "AI 工具/模型条款核对"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D13-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：网络库/工具许可审计（RTOS…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「 专题：网络库/工具许可审计（RTOS…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「 专题：网络库/工具许可审计（RTOS…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「 专题：网络库/工具许可审计（RTOS…」核对：SBOM 覆盖全部依赖 | 是否满足「SBOM 覆盖全部依赖」 | 命令 `pip-licenses --format=json > licenses.json`… | 通过 / 需复核（D13-new-004） |
| 检查维度 5 | 「 专题：网络库/工具许可审计（RTOS…」核对：高风险许可已处置 | 是否满足「高风险许可已处置」 | 命令 `pip-licenses --format=json > licenses.json`… | 通过 / 需复核（D13-new-004） |

## 资源与成本口径（D13-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1052 token / 输出约 292 token | 按示例单价折算 USD 0.000666；种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -52 dBm，帧长 60 B，CRC16=0xF60C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D13-new-004）

- **误区 1：** 把「把 GPL 库静态链接进闭源固件」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-new-004）。纠正：模型权重禁商用仍用于产品（记录 D13-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D13-new-004）。纠正：只查直接依赖不查传递依赖（记录 D13-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖模型权重禁商用仍用于产品，必须保留失败输出与 diff（D13-new-004）。纠正：SBOM 不随版本更新（记录 D13-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3532 示例：帧长 60 B、CRC16=0xF60C、RSSI -52 dBm、退避 4 s、输入约 1052 token/输出约 292 token（示例单价折算 USD 0.000666） 仅作口径说明，上板需仪器与环境记录（D13-new-004）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D13-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-new-004）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D13-new-004）。

## 放行检查（D13-new-004）

- [ ] SBOM 覆盖全部依赖（D13-new-004）
- [ ] 高风险许可已处置（D13-new-004）
- [ ] AI 工具/模型条款核对（D13-new-004）
- [ ] 法务记录签字（D13-new-004）
- [ ] 24 h 压力测试 0 HardFault（D13-new-004）
- [ ] 所有任务水线 ≥25%（D13-new-004）
- [ ] 已保存 `pip-licenses --format=json > licenses.json` 的原始输出、退出码与版本/日期（2026-12-16）（D13-new-004）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D13-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-new-004）

## 延伸阅读（D13-new-004）

- 配套深化页：[r05-deepen-004-license-audit-network-team-seat.md](r05-deepen-004-license-audit-network-team-seat.md)
- 同模块关联：[r05-009-cloud-dpa-terms.md](r05-009-cloud-dpa-terms.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与核验日期（D13-new-004）

以下来源用于「 专题：网络库/工具许可审计（RTOS 网络崩溃）」 口径核对（记录 D13-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-004）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-004）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-004）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-004）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-004）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-004）

---

**上一篇**：[固件/原理图外发控制——面向以太网 PHY的操作与验收](./r05-003-firmware-egress-control.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT项目MCP 工具权限最小化指南](./r05-005-mcp-tool-permissions.md)
