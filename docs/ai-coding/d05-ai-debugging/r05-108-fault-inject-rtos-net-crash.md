---
title: "面向RTOS 网络崩溃的故障注入与边界复现全流程"
description: "联网任务 HardFault/竞态/栈溢出场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 面向RTOS 网络崩溃的故障注入与边界复现全流程

「面向RTOS 网络崩溃的故障注入与边界复现全流程」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-108）。本页按故障注入与边界复现组织：验收命令为 `idf.py monitor`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。」，核验日期 2026-12-16；算例口径种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966）。

## 工程锚点表：面向RTOS 网络崩溃的故障注入与边界复…（D05-new-108）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D05-new-108 |
| 主题焦点 | 联网任务 HardFault/竞态/栈溢出场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-108 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D05-new-108 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D05-new-108 |
| 主验证命令 | `idf.py monitor` · 记录 D05-new-108 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-new-108 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-108 |

## 故障现象与参数对照：面向RTOS 网络崩溃的故障注入与边界复现全…（D05-new-108）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D05-new-108） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-108 的版本、链接与复查周期 |

## 可核验事实清单（D05-new-108）

- **事实 1：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D05-new-108）
- **事实 2：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D05-new-108）
- **事实 3：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-new-108）
- **事实 4：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D05-new-108）
- **事实 5：** ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-108）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-new-108）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-108）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-108）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-108）
- **事实 10：** 种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966）（D05-new-108）

## 问题背景与适用边界：面向RTOS 网络崩溃的故障注入与边界复…（D05-new-108）

对「面向RTOS 网络崩溃的故障注入与边界复现全流程」而言（D05-new-108），最省时间的顺序是先核对任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按故障注入与边界复现执行并保留 `idf.py monitor` 的原始输出。（记录 S5548-1198/1） 风险前置检查：网络回调中阻塞/递归导致栈溢出；同时避免 ISR 中调用非 FromISR API 或优先级配置错误。两项都要写成失败注入或回归用例（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。（记录 S5548-1198/2）

工作底稿里应保留这一条：ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-108）（D05-new-108 / S5548-1198）。现场记录要点：Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-108）；填写时附上 D05-new-108 与编号 S5548-1198（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。现场记录要点：每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-108）；填写时附上 D05-new-108 与编号 S5548-1198（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。

结合联网任务 HardFault/竞态/栈溢出的现场条件，种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966）（D05-new-108）；在 D05-new-108 中以 `idf.py monitor` 复验并登记 S5548-1198。在联网任务 HardFault/竞态/栈溢出任务里，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace，随后用 D05-new-108/S5548-1198 的记录对照预期。记录 D05-new-108/S5548-1198 的示例参数：36 B 帧、0x47EC 校验、-88 dBm、8 s 退避、1668/388 token（USD 0.000966）。

风险前置检查：网络回调中阻塞/递归导致栈溢出；同时避免 ISR 中调用非 FromISR API 或优先级配置错误（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。两项都要写成失败注入或回归用例（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。（记录 S5548-1198/3） 完成后把本页 D05-new-108 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5548-1198/4）

对 D05-new-108 的验收而言，J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计；核对通过后登记 S5548-1198。在联网任务 HardFault/竞态/栈溢出任务里，典型故障现象：任务卡死但看门狗未触发，随后用 D05-new-108/S5548-1198 的记录对照预期。复核清单第 D05-new-108 项：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.（编号 S5548-1198）。编号 S5548-1198（D05-new-108）的算例条件：CRC16=0x47EC，帧长 36 B，信号 -88 dBm，重试退避 8 s，预算 1668+388 token（USD 0.000966）。

围绕「面向RTOS 网络崩溃的故障注入与边界复现全流程」（记录 D05-new-108），工程对象是联网任务 HardFault/竞态/栈溢出，本轮用故障注入与边界复现把现象、证据与验收拆成可复跑步骤，种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966）。（记录 S5548-1198/5） 本页 S5548-1198 复算样例：0x47EC（CRC16）、36 B 载荷、-88 dBm、8 s、1668/388 token、USD 0.000966，记录于 D05-new-108。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。（记录 S5548-1198/6）

对 D05-new-108 而言，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260，这是后续判定与回归的依据（S5548-1198）。面向联网任务 HardFault/竞态/栈溢出，ISR 中调用非 FromISR API 或优先级配置错误；若偏差超阈值，按 D05-new-108 的步骤回退（S5548-1198）。复核 D05-new-108 时逐字确认：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（S5548-1198）。

## 关键结论与口径（8 条）（D05-new-108）

1. **范围与完成定义。** 「面向RTOS 网络崩溃的故障注入与边界复现全流程」的第一约束是边界：对象联网任务 HardFault/竞态/栈溢出，方法故障注入与边界复现，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-108：对象联网任务 HardFault/竞态/栈溢出，方法故障注入与边界复现，验收命令 `idf.py monitor`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 fault-inject-rtos-net-crash，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-108：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-108：先执行 `idf.py monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-108）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-108）：网络回调中阻塞/递归导致栈溢出；次级风险 ISR 中调用非 FromISR API 或优先级配置错误。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-108）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py monitor` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-108）：下次重跑 `idf.py monitor`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-new-108）

以下命令按联网任务 HardFault/竞态/栈溢出与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-108）（补充：见「面向RTOS 网络崩溃的故障注入与边界复现全流程」）。

```bash
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
arm-none-eabi-addr2line -pfiaC -e build/app.elf 0x0800abcd
gdb-multiarch -ex 'target remote :3333' -ex 'bt full' build/app.elf
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966）
sha256sum evidence_D05-new-108.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-108）

```text
# 观测点：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计
# 假设 1：网络回调中阻塞/递归导致栈溢出
# 假设 2：ISR 中调用非 FromISR API 或优先级配置错误
# 预期日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.
# 注入/回退：把任务栈减半 → 采集证据 → 恢复环境
# 判定：24 h 压力测试 0 HardFault
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 证据与判定表（D05-new-108）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向RTOS 网络崩溃的故障注入与边界复现全流程」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「面向RTOS 网络崩溃的故障注入与边界复现全流程」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「面向RTOS 网络崩溃的故障注入与边界复现全流程」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「面向RTOS 网络崩溃的故障注入与边界复现全流程」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-108） |
| 检查维度 5 | 「面向RTOS 网络崩溃的故障注入与边界复现全流程」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-108） |

## 成本与时间口径（D05-new-108）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1668 token / 输出约 388 token | 按示例单价折算 USD 0.000966；种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 36 B，CRC16=0x47EC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-108 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-new-108）

- **误区 1：** 把「网络回调中阻塞/递归导致栈溢出」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-108）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-108）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D05-new-108）。纠正：socket 多线程并发读写未加锁（记录 D05-new-108）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 ISR 中调用非 FromISR API 或优先级配置错误，必须保留失败输出与 diff（D05-new-108）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-new-108）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5548 示例：帧长 36 B、CRC16=0x47EC、RSSI -88 dBm、退避 8 s、输入约 1668 token/输出约 388 token（示例单价折算 USD 0.000966） 仅作口径说明，上板需仪器与环境记录（D05-new-108）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D05-new-108）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-108）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-108）。

## 验收核对表（D05-new-108）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-new-108）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-new-108）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-new-108）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-new-108）
- [ ] 24 h 压力测试 0 HardFault（D05-new-108）
- [ ] 所有任务水线 ≥25%（D05-new-108）
- [ ] 已保存 `idf.py monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-108）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D05-new-108）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-108）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-108）

## 关联阅读（D05-new-108）

- 同模块关联：[r05-066-context-pack-packet-capture.md](r05-066-context-pack-packet-capture.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-108）

以下来源用于「面向RTOS 网络崩溃的故障注入与边界复现全流程」 口径核对（记录 D05-new-108），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-108）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-108）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-108）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-108）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-108）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-108）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出抓包与仪器协作取证：证据、命令与回归](./r05-107-instrument-capture-rtos-net-crash.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[联网任务 HardFault/竞态/栈溢出的寄存器/配置差异对比：AI 辅助调试实战](./r05-109-register-diff-rtos-net-crash.md)
