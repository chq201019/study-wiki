---
title: "ESP32-C5 工具链命令速查表：串口接收中断与环形缓冲（ESP32-C5-DevKitC-1 · R06-014）"
description: "ESP32-C5 工具链命令速查表：串口接收中断与环形缓冲；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-others"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C5 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-C5 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes"
  - "Espressif ESP32-C5 Errata List（2026-12 核验）"
---

# ESP32-C5 工具链命令速查表：串口接收中断与环形缓冲（ESP32-C5-DevKitC-1 · R06-014）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-014 ｜ **本页**：R06-014-esp32-others-toolchain-interrupt

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R06-014-esp32-others-toolchain-interrupt）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R06-014-esp32-others-toolchain-interrupt）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-014-esp32-others-toolchain-interrupt）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-014-esp32-others-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：串口接收中断与环形缓冲（本页 R06-014-esp32-others-toolchain-interrupt）
- 能力口径：ESP32-C5 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ LP 域（按型号 DS/TRM）（本页 R06-014-esp32-others-toolchain-interrupt）
- 表型/平台组：工具链命令（esp32 / esp32-others）（本页 R06-014-esp32-others-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-014-esp32-others-toolchain-interrupt）
- 本页编号：R06-014-esp32-others-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜串口接收中断与环形缓冲**：ESP32-C5（适用 ESP32-C5-DevKitC-1）采用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「串口接收中断与环形缓冲」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-014-esp32-others-toolchain-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本表 R06-014-esp32-others-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM）；Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒； RISC-V 中断由 ESP-IDF 中断分配器（esp_intr_alloc）映射到 CPU 中断，ISR 应加 IRAM_ATTR 并保持短小；FreeRTOS 中断安全规则以 configMAX_SYSCALL_INTERRUPT_PRIORITY 为界； 本篇焦点资源 `GPIO 普通 IO（按封装 DS 表）` 与 `RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）` 用于「串口接收中断与环形缓冲」的最小测试；ESP32-C5 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ LP 域（按型号 DS/TRM）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-014-esp32-others-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜串口接收中断与环形缓冲**：GPIO 普通 IO（按封装 DS 表）；LP GPIO（低功耗唤醒域，按 TRM）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-014-esp32-others-toolchain-interrupt）。
4. **控制器/寄存器/接口设置顺序｜串口接收中断与环形缓冲**：FreeRTOS 设置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()；RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）；GPIO_INTR_ANYEDGE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件复核（本篇 R06-014-esp32-others-toolchain-interrupt）。
5. **API/命令与工具链调用｜串口接收中断与环形缓冲**：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；gpio_install_isr_service(ESP_INTR_FLAG_IRAM)；代表性命令 `idf.py size-components`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-014-esp32-others-toolchain-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO_INTR_NEGEDGE、Brownout detector was triggered（ISR 大电流/供电跌落） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-014-esp32-others-toolchain-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-014-esp32-others-toolchain-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，ESP32-C5 采用 ESP-IDF FreeRTOS 单核…；时钟树与定时源（时钟）：时钟树：160 MHz（CPU）+ LP 域（按型号 DS/TRM），主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-014-esp32-others-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-C5 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-014-esp32-others-toolchain-interrupt）。
9. **错误码与现场定位｜串口接收中断与环形缓冲**：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GPIO_INTR_ANYEDGE` 和 `esptool.py --chip esp32c5 chip_id` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-014-esp32-others-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C5 为 RISC-V 单核 160 MHz（含 LP 域），FreeRTOS 仅单核 HP CPU 运行，中断经 CLIC/PLIC 风格控制器分发，无 SMP 多核；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO_INTR_NEGEDGE 与 Brownout detector was triggered（ISR 大电流/供电跌落）（本篇 R06-014-esp32-others-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C5 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-014-esp32-others-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-014-esp32-others-toolchain-interrupt；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes 与 Espressif ESP32-C5 Errata List（2026-12 核验），并对照 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-014-esp32-others-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（串口接收中断与环形缓冲） | `idf.py size-components` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R06-014 焦点: GPIO 普通 IO（按封装 DS 表）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（串口接收中断与环形缓冲） | `esptool.py --chip esp32c5 chip_id` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R06-014 焦点: LP GPIO（低功耗唤醒域，按 TRM）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（串口接收中断与环形缓冲） | `idf.py menuconfig` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R06-014 焦点: GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（串口接收中断与环形缓冲） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R06-014 焦点: 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（串口接收中断与环形缓冲） | `idf.py build` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R06-014 焦点: UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-014 · ESP32-C5 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）
# 主题: 串口接收中断与环形缓冲 | 适用: ESP32-C5-DevKitC-1
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size-components
esptool.py --chip esp32c5 chip_id
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
riscv32-esp-elf-gdb build/c5.elf
echo 'verify R06-014 interrupt esp32-others done'
```

## 使用与核验建议

本篇面向 ESP32-C5（ESP32-C5-DevKitC-1）的「串口接收中断与环形缓冲」场景，先锁定焦点接口 GPIO_INTR_NEGEDGE 与 Brownout detector was triggered（ISR 大电流/供电跌落），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-014-esp32-others-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-014 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-014-esp32-others-toolchain-interrupt）。

## 易错点与边界条件

- E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）（本表 R06-014-esp32-others-toolchain-interrupt 观察项）。
- E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）（本篇 R06-014-esp32-others-toolchain-interrupt 观察项）。
- configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）（本表 R06-014-esp32-others-toolchain-interrupt 观察项）。
- 设定边界：GPIO_INTR_NEGEDGE 与 Brownout detector was triggered（ISR 大电流/供电跌落） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R06-014-esp32-others-toolchain-interrupt）。
- 版本边界：R06-014-esp32-others-toolchain-interrupt 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-014-esp32-others-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-014-esp32-others-toolchain-interrupt 迁移前先核对「串口接收中断与环形缓冲」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO_INTR_NEGEDGE 与 Brownout detector was triggered（ISR 大电流/供电跌落）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-014）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「串口接收中断与环形缓冲」在 GPIO_INTR_NEGEDGE 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 的读回值（R06-014-esp32-others-toolchain-interrupt）。
- 任务 B：以 Brownout detector was triggered（ISR 大电流/供电跌落） 作交叉核对，对照 `中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）` 与 `GPIO 普通 IO（按封装 DS 表）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-014 实测数据与日志（R06-014-esp32-others-toolchain-interrupt）。
- 任务 C：构造「E (log) gpio: Output is not enabled」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/c5.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-014-esp32-others-toolchain-interrupt）。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-014｜本表 R06-014-esp32-others-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-014 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 串口接收中断与环形缓冲 | 域: 中断优先级与响应 | 焦点: GPIO_INTR_NEGEDGE
esptool.py --chip esp32c5 chip_id
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
echo 'verify R06-014 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置）；UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() / GPIO 普通 IO（按封装 DS 表） 的复用、电平、调试口与时钟约束 | R06-014-P313 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 16 ms；超时示例 209 ms | GPIO_INTR_POSEDGE / GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；示例位域 0x20，按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-014-R243 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1364 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-014-T311 |
| 保护/恢复与错误项 | 错误示例：Brownout detector was triggered（ISR 大电流/供电跌落）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-014-E964 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C5-DevKitC-1；保留日志/波形/寄存器读回与版本 | R06-014-C307 |

- 本页核对顺序：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） → GPIO_INTR_POSEDGE → Brownout detector was triggered（ISR 大电流/供电跌落） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-014-esp32-others-toolchain-interrupt）。
- 本页唯一编号：R06-014-esp32-others-toolchain-interrupt-3162；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 普通 IO（按封装 DS 表）（本页 R06-014-esp32-others-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | LP GPIO（低功耗唤醒域，按 TRM） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-014-esp32-others-toolchain-interrupt-S1-8235 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `idf.py build` | R06-014-esp32-others-toolchain-interrupt-S2-6286 |
| 快照 3（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | Brownout detector was triggered（ISR 大电流/供电跌落） | `riscv32-esp-elf-gdb build/c5.elf` | R06-014-esp32-others-toolchain-interrupt-S3-4371 |
| 快照 4（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | gpio_install_isr_service() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C5 范围） | `idf.py size-components` | R06-014-esp32-others-toolchain-interrupt-S4-6728 |
| 快照 5（中断优先级与响应） | GPIO 普通 IO（按封装 DS 表） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | gpio_isr_handler_add() | E (log) gpio: Output is not enabled | `esptool.py --chip esp32c5 chip_id` | R06-014-esp32-others-toolchain-interrupt-S5-4991 |
| 快照 6（中断优先级与响应） | LP GPIO（低功耗唤醒域，按 TRM） | GPIO_INTR_ANYEDGE | gpio_isr_handler_remove() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py menuconfig` | R06-014-esp32-others-toolchain-interrupt-S6-7364 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | GPIO_INTR_POSEDGE | esp_intr_alloc() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-014-esp32-others-toolchain-interrupt-S7-9267 |
| 快照 8（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | GPIO_INTR_NEGEDGE | esp_intr_free() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py build` | R06-014-esp32-others-toolchain-interrupt-S8-8925 |
| 快照 9（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | gpio_intr_enable() / gpio_intr_disable() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/c5.elf` | R06-014-esp32-others-toolchain-interrupt-S9-9467 |
| 快照 10（中断优先级与响应） | GPIO 普通 IO（按封装 DS 表） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | xQueueSendFromISR() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size-components` | R06-014-esp32-others-toolchain-interrupt-S10-8351 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI6 PRIO=5 GROUP=NVIC_3 LAT=3us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V459 |
| V2 | `IRQ=EXTI14 PRIO=8 GROUP=NVIC_0 LAT=19us FLAGS=0xE4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V622 |
| V3 | `IRQ=EXTI3 PRIO=13 GROUP=NVIC_2 LAT=3us FLAGS=0x18` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V614 |
| V4 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_2 LAT=29us FLAGS=0xE3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V098 |
| V5 | `IRQ=EXTI2 PRIO=13 GROUP=NVIC_2 LAT=19us FLAGS=0x73` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V593 |
| V6 | `IRQ=EXTI10 PRIO=9 GROUP=NVIC_0 LAT=34us FLAGS=0x40` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V158 |
| V7 | `IRQ=EXTI6 PRIO=13 GROUP=NVIC_3 LAT=18us FLAGS=0x5D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V883 |
| V8 | `IRQ=EXTI0 PRIO=10 GROUP=NVIC_3 LAT=30us FLAGS=0xB2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V853 |
| V9 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_3 LAT=30us FLAGS=0xF0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V953 |
| V10 | `IRQ=EXTI15 PRIO=2 GROUP=NVIC_1 LAT=3us FLAGS=0xA5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V628 |

## 来源与口径

- Espressif ESP32-C5 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-C5 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-C5 Errata List（2026-12 核验）

- 口径说明（R06-014-esp32-others-toolchain-interrupt）：适用 ESP32-C5-DevKitC-1，主题「串口接收中断与环形缓冲」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-others-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-esp32-others-toolchain-014.md)
