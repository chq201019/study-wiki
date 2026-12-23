---
title: "深化：专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「 专题：网络库/工具许可审计（RTOS 网络崩溃）」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-004-license-audit-network.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移

「深化：专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-004）。本页按团队席位、成本与退出迁移组织：验收命令为 `pip-licenses --format=json > licenses.json`，通过标准为「SBOM 覆盖全部依赖」，核验日期 2026-12-16；算例口径种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685）。

## 场景事实卡：深化：专题：网络库/工具许可审计…（D13-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D13-deepen-004 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「 专题：网络库/工具许可审计（RTOS 网络崩溃）」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-004 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D13-deepen-004 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D13-deepen-004 |
| 主验证命令 | `pip-licenses --format=json > licenses.json` · 记录 D13-deepen-004 |
| 验收指标 | SBOM 覆盖全部依赖 · 记录 D13-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D13-deepen-004 |

## 参数、时序与日志速查：深化：专题：网络库/工具许可审计…（D13-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D13-deepen-004） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-004 的版本、链接与复查周期 |

## 事实与参数记录（D13-deepen-004）

- **事实 1：** 核查许可证类型（MIT/Apache-2.0/BSD/GPL/LGPL/商业）与静态链接/再分发义务。（D13-deepen-004）
- **事实 2：** GPL/LGPL 与闭源固件静态链接有合规风险，需法务确认或替换。（D13-deepen-004）
- **事实 3：** AI 工具/模型权重许可需核对商用、修改、再分发与输出归属条款。（D13-deepen-004）
- **事实 4：** 生成 SBOM（组件/版本/许可证/来源）并随版本归档。（D13-deepen-004）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D13-deepen-004）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-deepen-004）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D13-deepen-004）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D13-deepen-004）
- **事实 9：** 审计 MQTT/LwIP/TLS/BLE 等网络库与 AI 工具的许可证与商用限制：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D13-deepen-004）
- **事实 10：** 种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685）（D13-deepen-004）

## 场景说明与限制条件：深化：专题：网络库/工具许可审计…（D13-deepen-004）

D13-deepen-004 把「深化：专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移」当作可验证工程：对象联网任务 HardFault/竞态/栈溢出，方法团队席位、成本与退出迁移，预算口径种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685）。（记录 S3545-9527/1） 执行顺序采用单变量：先记录基线 `pip-licenses --format=json > licenses.json`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S3545-9527/2）

本页证据要求写明：种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685）（D13-deepen-004），并据此记录 S3545-9527。将 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace 列为 D13-deepen-004 的必填证据（编号 S3545-9527）。对 D13-deepen-004 的验收而言，J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计；核对通过后登记 S3545-9527。

在执行记录中补充：典型故障现象：HardFault 随机出现（网络负载高时），并由 D13-deepen-004 的验收清单核对（S3545-9527）。把上述事实落到联网任务 HardFault/竞态/栈溢出场景：典型故障现象：栈溢出覆盖相邻任务，最终以 `pip-licenses --format=json > licenses.json` 输出复核（D13-deepen-004 / S3545-9527）。本页 S3545-9527 复算样例：0x2409（CRC16）、73 B 载荷、-65 dBm、1 s、1065/305 token、USD 0.000685，记录于 D13-deepen-004。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Fatal Errors 文档的版本与访问日期（补充：见「深化：专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移」）。（记录 S3545-9527/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3545-9527/4）

检查 D13-deepen-004 时不要漏掉：日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033；把它对应到编号 S3545-9527 的命令输出。把上述事实落到联网任务 HardFault/竞态/栈溢出场景：把 GPL 库静态链接进闭源固件，最终以 `pip-licenses --format=json > licenses.json` 输出复核（D13-deepen-004 / S3545-9527）。本页证据要求写明：只查直接依赖不查传递依赖，并据此记录 S3545-9527。编号 S3545-9527（D13-deepen-004）的算例条件：CRC16=0x2409，帧长 73 B，信号 -65 dBm，重试退避 1 s，预算 1065+305 token（USD 0.000685）。

围绕「深化：专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移」（记录 D13-deepen-004），工程对象是联网任务 HardFault/竞态/栈溢出，本轮用团队席位、成本与退出迁移把现象、证据与验收拆成可复跑步骤，种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685）。（记录 S3545-9527/5） 对 D13-deepen-004 的预算口径（S3545-9527）：输入 1065 token、输出 305 token、折算 USD 0.000685；伴随 0x2409/73 B/-65 dBm/1 s 的复算参数。验收以「SBOM 覆盖全部依赖」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S3545-9527/6）

本页证据要求写明：扫描依赖与工具清单生成 SBOM，并据此记录 S3545-9527。从风险控制角度，核查许可证类型（MIT/Apache-2.0/BSD/GPL/LGPL/商业）与静态链接/再分发义务。（D13-deepen-004）；在 D13-deepen-004 中把它写成失败注入或回归用例（S3545-9527）。现场记录要点：AI 工具/模型权重许可需核对商用、修改、再分发与输出归属条款。（D13-deepen-004）；填写时附上 D13-deepen-004 与编号 S3545-9527。

## 落地步骤要点（8 条）（D13-deepen-004）

1. **范围与完成定义。** 处理「深化：专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移」时先固定完成定义：以 `pip-licenses --format=json > licenses.json` 复跑并满足「SBOM 覆盖全部依赖」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D13-deepen-004：对象联网任务 HardFault/竞态/栈溢出，方法团队席位、成本与退出迁移，验收命令 `pip-licenses --format=json > licenses.json`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档的适用版本、章节与本地 `pip-licenses --format=json > licenses.json` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 license-audit-network-team-seat，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。核验口径 D13-deepen-004：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-deepen-004：先执行 `pip-licenses --format=json > licenses.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 SBOM 覆盖全部依赖与异常路径；保留 `pip-licenses --format=json > licenses.json` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D13-deepen-004）：SBOM 覆盖全部依赖；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D13-deepen-004）：把 GPL 库静态链接进闭源固件；次级风险模型权重禁商用仍用于产品。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685） 记录。边界记录（D13-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D13-deepen-004）：下次重跑 `pip-licenses --format=json > licenses.json`，更新来源日期与遗留项清单。

## 可执行示例与模板（D13-deepen-004）

以下命令按联网任务 HardFault/竞态/栈溢出与团队席位、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-004）（补充：见「深化：专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移」）。

```bash
pip-licenses --format=json > licenses.json
licensee detect --json
grep -RniE 'GPL|AGPL|commercial|non-commercial' licenses.json | head
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685）
sha256sum evidence_D13-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-004）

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

## 记录与判定表（D13-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：网络库/工具许可审计（RTOS…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：专题：网络库/工具许可审计（RTOS…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：专题：网络库/工具许可审计（RTOS…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：专题：网络库/工具许可审计（RTOS…」核对：SBOM 覆盖全部依赖 | 是否满足「SBOM 覆盖全部依赖」 | 命令 `pip-licenses --format=json > licenses.json`… | 通过 / 需复核（D13-deepen-004） |
| 检查维度 5 | 「深化：专题：网络库/工具许可审计（RTOS…」核对：高风险许可已处置 | 是否满足「高风险许可已处置」 | 命令 `pip-licenses --format=json > licenses.json`… | 通过 / 需复核（D13-deepen-004） |

## 预算与权限边界表（D13-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1065 token / 输出约 305 token | 按示例单价折算 USD 0.000685；种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -65 dBm，帧长 73 B，CRC16=0x2409 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-deepen-004）

- **误区 1：** 把「把 GPL 库静态链接进闭源固件」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-004）。纠正：模型权重禁商用仍用于产品（记录 D13-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D13-deepen-004）。纠正：只查直接依赖不查传递依赖（记录 D13-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖模型权重禁商用仍用于产品，必须保留失败输出与 diff（D13-deepen-004）。纠正：SBOM 不随版本更新（记录 D13-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3545 示例：帧长 73 B、CRC16=0x2409、RSSI -65 dBm、退避 1 s、输入约 1065 token/输出约 305 token（示例单价折算 USD 0.000685） 仅作口径说明，上板需仪器与环境记录（D13-deepen-004）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D13-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-004）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D13-deepen-004）。

## 验收核对表（D13-deepen-004）

- [ ] SBOM 覆盖全部依赖（D13-deepen-004）
- [ ] 高风险许可已处置（D13-deepen-004）
- [ ] AI 工具/模型条款核对（D13-deepen-004）
- [ ] 法务记录签字（D13-deepen-004）
- [ ] 24 h 压力测试 0 HardFault（D13-deepen-004）
- [ ] 所有任务水线 ≥25%（D13-deepen-004）
- [ ] 已保存 `pip-licenses --format=json > licenses.json` 的原始输出、退出码与版本/日期（2026-12-16）（D13-deepen-004）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D13-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-004）

## 相关条目（D13-deepen-004）

- 基础页：[r05-004-license-audit-network.md](r05-004-license-audit-network.md)
- 同模块关联：[r05-deepen-007-log-retention-policy-cross-tool.md](r05-deepen-007-log-retention-policy-cross-tool.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与核验日期（D13-deepen-004）

以下来源用于「深化：专题：网络库/工具许可审计（RTOS 网络崩溃…」 口径核对（记录 D13-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）

---

**上一篇**：[固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志](./r05-deepen-003-firmware-egress-control-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可](./r05-deepen-005-mcp-tool-permissions-audit-license.md)
