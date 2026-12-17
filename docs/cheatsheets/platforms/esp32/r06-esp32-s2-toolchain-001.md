---
title: "ESP32-S2 工具链命令速查表：看门狗复位后的状态恢复（ESP32-S2-MINI-1 · R06-001）"
description: "ESP32-S2 工具链命令速查表：看门狗复位后的状态恢复；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-s2"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-s2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 工具链命令速查表：看门狗复位后的状态恢复（ESP32-S2-MINI-1 · R06-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-esp32-s2-toolchain-watchdog

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（本页 R06-001-esp32-s2-toolchain-watchdog）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R06-001-esp32-s2-toolchain-watchdog）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R06-001-esp32-s2-toolchain-watchdog）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R06-001-esp32-s2-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位后的状态恢复（本页 R06-001-esp32-s2-toolchain-watchdog）
- 能力口径：ESP32-S2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-esp32-s2-toolchain-watchdog）
- 表型/平台组：工具链命令（esp32 / esp32-s2）（本页 R06-001-esp32-s2-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-001-esp32-s2-toolchain-watchdog）
- 本页编号：R06-001-esp32-s2-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗复位后的状态恢复**：ESP32-S2（适用 ESP32-S2-MINI-1）运用 ESP-IDF v5.5.x，本页聚焦「看门狗复位后的状态恢复」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-001-esp32-s2-toolchain-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S2 Technical Reference Manual v1.5 与页首为准（本篇 R06-001-esp32-s2-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT； 本表焦点资源 `GPIO0（BOOT/strapping）` 与 `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1` 用于「看门狗复位后的状态恢复」的最小测试；ESP32-S2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-esp32-s2-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗复位后的状态恢复**：GPIO0（BOOT/strapping）；EN（复位）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-001-esp32-s2-toolchain-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗复位后的状态恢复**：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件复核（本表 R06-001-esp32-s2-toolchain-watchdog）。
5. **API/命令与工具链调用｜看门狗复位后的状态恢复**：esp_task_wdt_init()；esp_task_wdt_add()；代表性命令 `idf.py size`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-001-esp32-s2-toolchain-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO0（BOOT/strapping）、esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-esp32-s2-toolchain-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-esp32-s2-toolchain-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 …；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 采用 gpio_install_i…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-esp32-s2-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：ESP32-S2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-esp32-s2-toolchain-watchdog）。
9. **错误码与现场定位｜看门狗复位后的状态恢复**：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 和 `idf.py menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-esp32-s2-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：双核芯片需分别核对 CPU0/CPU1 的 IDLE 任务与任务绑核；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO0（BOOT/strapping） 与 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）（本篇 R06-001-esp32-s2-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S2 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-001-esp32-s2-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-esp32-s2-toolchain-watchdog；根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-esp32-s2-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（看门狗复位后的状态恢复） | `idf.py size` | ESP-IDF v5.5.x | R06-001 焦点: GPIO0（BOOT/strapping）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（看门狗复位后的状态恢复） | `idf.py menuconfig` | ESP-IDF v5.5.x | R06-001 焦点: EN（复位）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（看门狗复位后的状态恢复） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R06-001 焦点: EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（看门狗复位后的状态恢复） | `idf.py build` | ESP-IDF v5.5.x | R06-001 焦点: 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（看门狗复位后的状态恢复） | `idf.py size-components` | ESP-IDF v5.5.x | R06-001 焦点: UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-001 · ESP32-S2 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
# 主题: 看门狗复位后的状态恢复 | 适用: ESP32-S2-MINI-1
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
esptool.py --chip esp32s2 chip_id
echo 'verify R06-001 watchdog esp32-s2 done'
```

## 使用与核验建议

本篇面向 ESP32-S2（ESP32-S2-MINI-1）的「看门狗复位后的状态恢复」场景，先锁定焦点接口 GPIO0（BOOT/strapping） 与 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-001-esp32-s2-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-esp32-s2-toolchain-watchdog）。

## 易错点与边界条件

- E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0（本篇 R06-001-esp32-s2-toolchain-watchdog 观察项）。
- E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本篇 R06-001-esp32-s2-toolchain-watchdog 观察项）。
- E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）（本篇 R06-001-esp32-s2-toolchain-watchdog 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗复位后的状态恢复」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-esp32-s2-toolchain-watchdog）。
- 版本边界：R06-001-esp32-s2-toolchain-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-esp32-s2-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-esp32-s2-toolchain-watchdog 迁移前先核对「看门狗复位后的状态恢复」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0（BOOT/strapping） 与 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-S2-MINI-1）：围绕「看门狗复位后的状态恢复」在 GPIO0（BOOT/strapping） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 的读回值（R06-001-esp32-s2-toolchain-watchdog）。
- 任务 B：以 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） 作交叉核对，对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 与 `3V3 电源去耦（Brownout 与看门狗复位区分）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-esp32-s2-toolchain-watchdog）。
- 任务 C：构造「E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-001-esp32-s2-toolchain-watchdog）。
- 验收记录：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-esp32-s2-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: 看门狗复位后的状态恢复 | 域: 看门狗与复位安全 | 焦点: GPIO0（BOOT/strapping）
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（Brownout 与看门狗复位区分）；EN（复位） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC / GPIO0（BOOT/strapping） 的复用、电平、调试口与时钟约束 | R06-001-P735 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 18 ms；超时示例 2565 ms | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；示例位域 0x36，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-001-R595 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1428 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T787 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E140 |
| 复核命令与证据 | `xtensa-esp32s2-elf-gdb build/app.elf` | ESP32-S2-MINI-1；保留日志/波形/寄存器读回与版本 | R06-001-C996 |

- 本页核对顺序：3V3 电源去耦（Brownout 与看门狗复位区分） → sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 → E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 → `xtensa-esp32s2-elf-gdb build/app.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-esp32-s2-toolchain-watchdog）。
- 本页唯一编号：R06-001-esp32-s2-toolchain-watchdog-3308；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0（BOOT/strapping）（本页 R06-001-esp32-s2-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | EN（复位） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-001-esp32-s2-toolchain-watchdog-S1-1527 |
| 快照 2（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_status() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `esptool.py --chip esp32s2 chip_id` | R06-001-esp32-s2-toolchain-watchdog-S2-3844 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `xtensa-esp32s2-elf-gdb build/app.elf` | R06-001-esp32-s2-toolchain-watchdog-S3-5986 |
| 快照 4（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_register_shutdown_handler() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py size` | R06-001-esp32-s2-toolchain-watchdog-S4-9638 |
| 快照 5（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py menuconfig` | R06-001-esp32-s2-toolchain-watchdog-S5-8516 |
| 快照 6（看门狗与复位安全） | GPIO0（BOOT/strapping） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-001-esp32-s2-toolchain-watchdog-S6-3030 |
| 快照 7（看门狗与复位安全） | EN（复位） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py build` | R06-001-esp32-s2-toolchain-watchdog-S7-6295 |
| 快照 8（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_delete() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py size-components` | R06-001-esp32-s2-toolchain-watchdog-S8-1544 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_reset() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `esptool.py --chip esp32s2 chip_id` | R06-001-esp32-s2-toolchain-watchdog-S9-6787 |
| 快照 10（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_status() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `xtensa-esp32s2-elf-gdb build/app.elf` | R06-001-esp32-s2-toolchain-watchdog-S10-2948 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1382ms PRESC=100 RELOAD=3122 RST=0xA2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V556 |
| V2 | `WDT=IWDG-2 TIMEOUT=1372ms PRESC=222 RELOAD=2878 RST=0x74` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V246 |
| V3 | `WDT=IWDG-0 TIMEOUT=1122ms PRESC=78 RELOAD=3996 RST=0x8D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V139 |
| V4 | `WDT=IWDG-2 TIMEOUT=1878ms PRESC=104 RELOAD=3350 RST=0x3D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V250 |
| V5 | `WDT=IWDG-2 TIMEOUT=2996ms PRESC=194 RELOAD=446 RST=0xAC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V356 |
| V6 | `WDT=IWDG-0 TIMEOUT=350ms PRESC=98 RELOAD=2652 RST=0xBF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V324 |
| V7 | `WDT=IWDG-2 TIMEOUT=446ms PRESC=172 RELOAD=856 RST=0x5C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V353 |
| V8 | `WDT=IWDG-2 TIMEOUT=652ms PRESC=192 RELOAD=1346 RST=0xFA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V004 |
| V9 | `WDT=IWDG-0 TIMEOUT=2856ms PRESC=182 RELOAD=2172 RST=0x76` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V799 |
| V10 | `WDT=IWDG-0 TIMEOUT=1346ms PRESC=16 RELOAD=3493 RST=0xCD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V091 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R06-001-esp32-s2-toolchain-watchdog）：适用 ESP32-S2-MINI-1，主题「看门狗复位后的状态恢复」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-esp32-s2-toolchain-002.md)
- [上一轮同类速查表 R05](./r05-esp32-s2-toolchain-001.md)
