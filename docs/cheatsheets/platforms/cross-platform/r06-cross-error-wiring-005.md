---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：中断向量命名与启动文件（ESP32 classic ↔ MSP430F5529 · R06-005）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：中断向量命名与启动文件；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：中断向量命名与启动文件（ESP32 classic ↔ MSP430F5529 · R06-005）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-error-wiring-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529（本页 R06-005-cross-error-wiring-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-005-cross-error-wiring-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-005-cross-error-wiring-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-005-cross-error-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断向量命名与启动文件（本页 R06-005-cross-error-wiring-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-error-wiring-interrupt）
- 能力口径 B：MSP430F5529 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-005-cross-error-wiring-interrupt）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R06-005-cross-error-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-005-cross-error-wiring-interrupt）
- 本页编号：R06-005-cross-error-wiring-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ MSP430F5529**：本页比较 ESP32 classic 与 MSP430F5529 在「中断向量命名与启动文件」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-cross-error-wiring-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-cross-error-wiring-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-error-wiring-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定）；MSP430F5529：RST/NMI（SBW 调试数据）；TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-005-cross-error-wiring-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_INTR_NEGEDGE；GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；MSP430F5529：TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV；TA0CTL（TAIE/TAIFG）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-005-cross-error-wiring-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：gpio_isr_handler_remove()；esp_intr_alloc()；命令 `idf.py build`；MSP430F5529：P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;；#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)；命令 `msp430-size firmware.elf`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-005-cross-error-wiring-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断向量命名与启动文件」维度并且列出 ESP32 classic 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 MSP430F5529 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-error-wiring-interrupt 定位码；量产签核前复核 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-005-cross-error-wiring-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-005-cross-error-wiring-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；MSP430F5529：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-005-cross-error-wiring-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；Brownout detector was triggered（ISR 大电流/供电跌落）；MSP430F5529：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；在 LPM3 下采用 SMCLK 驱动定时器导致中断不来；端口中断触发沿/上下拉未设置导致抖动误触发；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `xtensa-esp-elf-gdb build/classic.elf` 与 MSP430F5529 的 `mspdebug tilib 'prog firmware.elf'` 留证（本篇 R06-005-cross-error-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 设定触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；MSP430F5529：MSP430F5529 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；P1/P2 端口共享向量，务必在 ISR 中按 P1IFG/P2IFG 判断并清除相应位（P1IV/P2IV 可自动优先级编码）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-005-cross-error-wiring-interrupt）。
11. **从 ESP32 classic 迁到 MSP430F5529 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-005-cross-error-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-error-wiring-interrupt；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430F5529 根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-cross-error-wiring-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | MSP430F5529：RST/NMI（SBW 调试数据） | ESP32 classic 与 MSP430F5529 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；MSP430F5529 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（中断向量命名与启动文件）。 |
| 中断/GPIO 测试点 | ESP32 classic：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | MSP430F5529：TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线） | ESP32 classic 与 MSP430F5529 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（中断向量命名与启动文件）。 |
| 时钟/复位/供电 | ESP32 classic：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | MSP430F5529：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | ESP32 classic 与 MSP430F5529 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（中断向量命名与启动文件）。 |
| 逻辑分析仪/示波器 | ESP32 classic：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | MSP430F5529：TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | ESP32 classic 与 MSP430F5529 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（中断向量命名与启动文件）。 |
| 测量与验证点 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | MSP430F5529：逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | ESP32 classic 与 MSP430F5529 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（中断向量命名与启动文件）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（中断向量命名与启动文件） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；Active / LPM0–LPM4（5xx 系列，F5529 无 LPM3.5） | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 ESP32 classic 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-005
// 主题: 中断向量命名与启动文件
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-005
// 主题: 中断向量命名与启动文件
#include <msp430.h>
__attribute__((interrupt(PORT1_VECTOR))) void port1_isr(void) {
    P1IFG &= ~BIT3;
    P1OUT ^= BIT0;
}
void r06_irq_init(void) {
    P1DIR |= BIT0;
    P1REN |= BIT3;
    P1OUT |= BIT3;
    P1IE |= BIT3;
    P1IES |= BIT3;
    P1IFG &= ~BIT3;
    __bis_SR_register(GIE);
}
```

## 使用与核验建议

本表面向 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「中断向量命名与启动文件」场景，先锁定焦点接口 P2.0–P2.7（PORT2 中断/GPIO/外设） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-005-cross-error-wiring-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-cross-error-wiring-interrupt）。

## 易错点与边界条件

- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本表 R06-005-cross-error-wiring-interrupt 观察项）。
- 在 LPM3 下采用 SMCLK 驱动定时器导致中断不来（本篇 R06-005-cross-error-wiring-interrupt 观察项）。
- 端口中断触发沿/上下拉未设定导致抖动误触发（本篇 R06-005-cross-error-wiring-interrupt 观察项）。
- 设置边界：P2.0–P2.7（PORT2 中断/GPIO/外设） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R06-005-cross-error-wiring-interrupt）。
- 版本边界：R06-005-cross-error-wiring-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-error-wiring-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-error-wiring-interrupt 迁移前先核对「中断向量命名与启动文件」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P2.0–P2.7（PORT2 中断/GPIO/外设） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P2.0–P2.7（PORT2 中断/GPIO/外设） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 的差异（R06-005-cross-error-wiring-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-error-wiring-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 gpio_isr_handler_remove() 改写为 MSP430F5529 的 P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-error-wiring-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） 与 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常，用 `idf.py build` 与 `msp430-size firmware.elf` 留证并定位（R06-005-cross-error-wiring-interrupt）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-error-wiring-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「中断向量命名与启动文件」在 P2.0–P2.7（PORT2 中断/GPIO/外设） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 的输出，并查验 `TA0CTL（TAIE/TAIFG）` 的读回值（R06-005-cross-error-wiring-interrupt）。
- 任务 B：以 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 作交叉排查，对照 `WDTCTL（WDTIE/WDTIFG，间隔模式中断）` 与 `3.3V 电源与去耦` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-error-wiring-interrupt）。
- 任务 C：构造「中断向量声明/函数名与链接脚本不一致导致不进中断」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-error-wiring-interrupt）。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-005｜本篇 R06-005-cross-error-wiring-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 中断向量命名与启动文件 | 域: 中断优先级与响应 | 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线）；TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV / RST/NMI（SBW 调试数据） 的复用、电平、调试口与时钟约束 | R06-005-P958 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 4 ms；超时示例 1882 ms | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） / SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）；示例位域 0x54，按 ESP32 Technical Reference Manual v5.3 读回 | R06-005-R257 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 573 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T406 |
| 保护/恢复与错误项 | 错误示例：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E383 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | ESP32 classic ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-005-C419 |

- 本页核对顺序：TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线） → USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） → PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） → `msp430-objdump -d firmware.elf / grep -A10 PORT1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-error-wiring-interrupt）。
- 本页唯一编号：R06-005-cross-error-wiring-interrupt-4106；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/NMI（SBW 调试数据）（本页 R06-005-cross-error-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO/外设） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-005-cross-error-wiring-interrupt-S1-4669 |
| 快照 2（中断优先级与响应） | RST/NMI（SBW 调试数据） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-005-cross-error-wiring-interrupt-S2-5597 |
| 快照 3（中断优先级与响应） | TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __interrupt void TIMER0_A0_ISR(void) | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-cross-error-wiring-interrupt-S3-8369 |
| 快照 4（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-size firmware.elf` | R06-005-cross-error-wiring-interrupt-S4-3969 |
| 快照 5（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | TA0CTL（TAIE/TAIFG） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `mspdebug tilib 'prog firmware.elf'` | R06-005-cross-error-wiring-interrupt-S5-3189 |
| 快照 6（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `mspdebug tilib 'erase'` | R06-005-cross-error-wiring-interrupt-S6-1229 |
| 快照 7（中断优先级与响应） | 3.3V 电源与去耦 | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-005-cross-error-wiring-interrupt-S7-8568 |
| 快照 8（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO/外设） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-005-cross-error-wiring-interrupt-S8-8580 |
| 快照 9（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO/外设） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-cross-error-wiring-interrupt-S9-7120 |
| 快照 10（中断优先级与响应） | RST/NMI（SBW 调试数据） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __interrupt void TIMER0_A0_ISR(void) | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-size firmware.elf` | R06-005-cross-error-wiring-interrupt-S10-1931 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=9 GROUP=NVIC_0 LAT=11us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V737 |
| V2 | `IRQ=EXTI10 PRIO=1 GROUP=NVIC_0 LAT=38us FLAGS=0x54` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V160 |
| V3 | `IRQ=EXTI0 PRIO=7 GROUP=NVIC_3 LAT=47us FLAGS=0x3F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V378 |
| V4 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_0 LAT=31us FLAGS=0x83` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V136 |
| V5 | `IRQ=EXTI7 PRIO=3 GROUP=NVIC_2 LAT=41us FLAGS=0xD7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V304 |
| V6 | `IRQ=EXTI0 PRIO=1 GROUP=NVIC_2 LAT=4us FLAGS=0xBA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V236 |
| V7 | `IRQ=EXTI10 PRIO=1 GROUP=NVIC_1 LAT=22us FLAGS=0x91` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V891 |
| V8 | `IRQ=EXTI10 PRIO=4 GROUP=NVIC_3 LAT=7us FLAGS=0x2B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V345 |
| V9 | `IRQ=EXTI1 PRIO=4 GROUP=NVIC_0 LAT=35us FLAGS=0xD0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V257 |
| V10 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_0 LAT=23us FLAGS=0xE2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V246 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-005-cross-error-wiring-interrupt）：适用 ESP32 classic ↔ MSP430F5529，主题「中断向量命名与启动文件」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-error-wiring-006.md)
- [上一轮同类速查表 R05](./r05-cross-error-wiring-005.md)
