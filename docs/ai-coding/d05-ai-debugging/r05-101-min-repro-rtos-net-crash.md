---
title: "联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归"
description: "联网任务 HardFault/竞态/栈溢出场景下的最小可复现构建：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "rtos-net-crash", "topic/rtos"]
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

# 联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归

「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-101）。本页按最小可复现构建组织：验收命令为 `idf.py monitor`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」）。」，核验日期 2026-12-16；算例口径种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523）。

## 本页信息卡：联网任务 HardFault/竞态…（D05-new-101）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D05-new-101 |
| 主题焦点 | 联网任务 HardFault/竞态/栈溢出场景下的最小可复现构建：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-101 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D05-new-101 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D05-new-101 |
| 主验证命令 | `idf.py monitor` · 记录 D05-new-101 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-new-101 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-101 |

## 寄存器与命令速查：联网任务 HardFault/竞态/栈溢出…（D05-new-101）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D05-new-101） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-101 的版本、链接与复查周期 |

## 本页事实清单（D05-new-101）

- **事实 1：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D05-new-101）
- **事实 2：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D05-new-101）
- **事实 3：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-new-101）
- **事实 4：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D05-new-101）
- **事实 5：** ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-101）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-new-101）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-new-101）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-new-101）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-new-101）
- **事实 10：** 种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523）（D05-new-101）

## 场景拆解与工程边界：联网任务 HardFault/竞态…（D05-new-101）

D05-new-101 把「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」当作可验证工程：对象联网任务 HardFault/竞态/栈溢出，方法最小可复现构建，预算口径种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523）。（记录 S4869-2159/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S4869-2159/2）

检查 D05-new-101 时不要漏掉：写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包；把它对应到编号 S4869-2159 的命令输出。记录 D05-new-101 的关键前提：把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录；对应 S4869-2159 的证据文件。记录 D05-new-101 的关键前提：Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D05-new-101）；对应 S4869-2159 的证据文件。

在执行记录中补充：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-new-101），并由 D05-new-101 的验收清单核对（S4869-2159）。从风险控制角度，ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-101）；在 D05-new-101 中把它写成失败注入或回归用例（S4869-2159）。记录 D05-new-101/S4869-2159 的示例参数：77 B 帧、0x8375 校验、-69 dBm、16 s 退避、989/189 token（USD 0.000523）。

风险前置检查：网络回调中阻塞/递归导致栈溢出；同时避免 ISR 中调用非 FromISR API 或优先级配置错误（补充：见「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」）。两项都要写成失败注入或回归用例（补充：见「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」）。（记录 S4869-2159/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类联网任务 HardFault/竞态/栈溢出故障先读本页清单避免重复踩坑。（记录 S4869-2159/4）

围绕 D05-new-101，把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-new-101）；该条对应记录编号 S4869-2159。执行最小可复现构建时注意：记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-new-101）；最终由 D05-new-101 的清单核验（S4869-2159）。检查 D05-new-101 时不要漏掉：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程；把它对应到编号 S4869-2159 的命令输出。本页 S4869-2159 复算样例：0x8375（CRC16）、77 B 载荷、-69 dBm、16 s、989/189 token、USD 0.000523，记录于 D05-new-101。

「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」是 D05-new-101 的核心记录：对象联网任务 HardFault/竞态/栈溢出，方法最小可复现构建，所有数值均标注来源/测试条件，种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523）。（记录 S4869-2159/5） 编号 S4869-2159（D05-new-101）的算例条件：CRC16=0x8375，帧长 77 B，信号 -69 dBm，重试退避 16 s，预算 989+189 token（USD 0.000523）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类联网任务 HardFault/竞态/栈溢出故障先读本页清单避免重复踩坑（补充：见「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」）。（记录 S4869-2159/6）

复核清单第 D05-new-101 项：panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs（编号 S4869-2159）。结合联网任务 HardFault/竞态/栈溢出的现场条件，典型故障现象：HardFault 随机出现（网络负载高时）；在 D05-new-101 中以 `idf.py monitor` 复验并登记 S4869-2159。记录 D05-new-101 的关键前提：典型故障现象：栈溢出覆盖相邻任务；对应 S4869-2159 的证据文件。

## 落地步骤要点（8 条）（D05-new-101）

1. **范围与完成定义。** 处理「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据、命令与回归」时先固定完成定义：以 `idf.py monitor` 复跑并满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D05-new-101：对象联网任务 HardFault/竞态/栈溢出，方法最小可复现构建，验收命令 `idf.py monitor`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 min-repro-rtos-net-crash，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-101：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py monitor` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-101：先执行 `idf.py monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。与异常路径；保留 `idf.py monitor` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-101）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-101）：网络回调中阻塞/递归导致栈溢出；次级风险 ISR 中调用非 FromISR API 或优先级配置错误。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-101）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-101）：下次重跑 `idf.py monitor`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-101）

以下命令按联网任务 HardFault/竞态/栈溢出与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-101）。

```bash
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
arm-none-eabi-addr2line -pfiaC -e build/app.elf 0x0800abcd
gdb-multiarch -ex 'target remote :3333' -ex 'bt full' build/app.elf
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523）
sha256sum evidence_D05-new-101.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-101）

```text
# 观测点：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计
# 假设 1：网络回调中阻塞/递归导致栈溢出
# 假设 2：ISR 中调用非 FromISR API 或优先级配置错误
# 预期日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.
# 注入/回退：把任务栈减半 → 采集证据 → 恢复环境
# 判定：24 h 压力测试 0 HardFault
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 风险与证据矩阵（D05-new-101）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「联网任务 HardFault/竞态/栈溢出…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「联网任务 HardFault/竞态/栈溢出…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「联网任务 HardFault/竞态/栈溢出…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「联网任务 HardFault/竞态/栈溢出…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-101） |
| 检查维度 5 | 「联网任务 HardFault/竞态/栈溢出…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-101） |

## 成本与时间口径（D05-new-101）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 989 token / 输出约 189 token | 按示例单价折算 USD 0.000523；种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 77 B，CRC16=0x8375 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-101 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-new-101）

- **误区 1：** 把「网络回调中阻塞/递归导致栈溢出」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-101）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-101）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D05-new-101）。纠正：socket 多线程并发读写未加锁（记录 D05-new-101）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 ISR 中调用非 FromISR API 或优先级配置错误，必须保留失败输出与 diff（D05-new-101）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-new-101）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4869 示例：帧长 77 B、CRC16=0x8375、RSSI -69 dBm、退避 16 s、输入约 989 token/输出约 189 token（示例单价折算 USD 0.000523） 仅作口径说明，上板需仪器与环境记录（D05-new-101）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D05-new-101）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-101）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-101）。

## 核对清单（D05-new-101）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-new-101）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-new-101）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-new-101）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-new-101）
- [ ] 24 h 压力测试 0 HardFault（D05-new-101）
- [ ] 所有任务水线 ≥25%（D05-new-101）
- [ ] 已保存 `idf.py monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-101）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D05-new-101）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-101）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-101）

## 延伸阅读（D05-new-101）

- 同模块关联：[r05-045-hypothesis-loop-lorawan.md](r05-045-hypothesis-loop-lorawan.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-101）

以下来源用于「联网任务 HardFault/竞态/栈溢出最小可复现构建：证据…」 口径核对（记录 D05-new-101），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-101）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-101）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-101）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-101）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-101）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-101）

---

**上一篇**：[AI 辅助调试——串口 AT 模组与 UART 日志排错×修复验证与回归防复发](./r05-100-fix-regression-at-uart.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向RTOS 网络崩溃的日志分级与断点调试全流程](./r05-102-logs-breakpoints-rtos-net-crash.md)
