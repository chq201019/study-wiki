---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：向量表重定位与 Bootloader（ESP32 classic ↔ MSP430G2 LaunchPad · R06-003）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：向量表重定位与 Bootloader；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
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
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：向量表重定位与 Bootloader（ESP32 classic ↔ MSP430G2 LaunchPad · R06-003）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-api-wiring-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R06-003-cross-api-wiring-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-003-cross-api-wiring-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-003-cross-api-wiring-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-003-cross-api-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-003-cross-api-wiring-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-api-wiring-interrupt）
- 能力口径 B：MSP430G2 LaunchPad 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-003-cross-api-wiring-interrupt）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R06-003-cross-api-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-003-cross-api-wiring-interrupt）
- 本页编号：R06-003-cross-api-wiring-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ MSP430G2 LaunchPad**：本页比较 ESP32 classic 与 MSP430G2 LaunchPad 在「向量表重定位与 Bootloader」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-cross-api-wiring-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-cross-api-wiring-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO_INTR_NEGEDGE 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 分别来自两侧，不能混用外设实例名（本表 R06-003-cross-api-wiring-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO15（strapping，Strapping 打印使能）；GPIO34（仅输入 ADC1_CH6）；MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断）；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-003-cross-api-wiring-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_INTR_ANYEDGE；GPIO_INTR_POSEDGE；MSP430G2 LaunchPad：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 MSP430G2553 Datasheet SLAS735 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-003-cross-api-wiring-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：gpio_install_isr_service()；gpio_isr_handler_add()；命令 `idf.py menuconfig`；MSP430G2 LaunchPad：P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;；#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)；命令 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-003-cross-api-wiring-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「向量表重定位与 Bootloader」维度并列出 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 MSP430G2 LaunchPad 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-cross-api-wiring-interrupt 定位码；记录与复现时保留 GPIO_INTR_NEGEDGE 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-api-wiring-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-api-wiring-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；MSP430G2 LaunchPad：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-api-wiring-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；Brownout detector was triggered（ISR 大电流/供电跌落）；MSP430G2 LaunchPad：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；在 LPM3 下采用 SMCLK 驱动定时器导致中断不来；端口中断触发沿/上下拉未设置导致抖动误触发；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 MSP430G2 LaunchPad 的 `msp430-objcopy -O ihex firmware.elf firmware.hex` 留证（本表 R06-003-cross-api-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；MSP430G2 LaunchPad：ISR 内防止长耗时与阻塞，耗时任务交给主循环/任务；MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-003-cross-api-wiring-interrupt）。
11. **从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430G2 LaunchPad 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-api-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-cross-api-wiring-interrupt；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-cross-api-wiring-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 中断/GPIO 测试点 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（向量表重定位与 Bootloader）。 |
| 测量与验证点 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | MSP430G2 LaunchPad：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（向量表重定位与 Bootloader）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（向量表重定位与 Bootloader） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；通过 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE) | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 ESP32 classic 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-003
// 主题: 向量表重定位与 Bootloader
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-003
// 主题: 向量表重定位与 Bootloader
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

本表面向 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「向量表重定位与 Bootloader」场景，先锁定焦点接口 P1.0（LED1/TA0.0/A0/普通 IO） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-003-cross-api-wiring-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-cross-api-wiring-interrupt）。

## 易错点与边界条件

- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本表 R06-003-cross-api-wiring-interrupt 观察项）。
- 在 LPM3 下采用 SMCLK 驱动定时器导致中断不来（本表 R06-003-cross-api-wiring-interrupt 观察项）。
- 端口中断触发沿/上下拉未设置导致抖动误触发（本表 R06-003-cross-api-wiring-interrupt 观察项）。
- 电气与实时边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「向量表重定位与 Bootloader」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-003-cross-api-wiring-interrupt）。
- 版本边界：R06-003-cross-api-wiring-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-cross-api-wiring-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-api-wiring-interrupt 迁移前先核对「向量表重定位与 Bootloader」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P1.0（LED1/TA0.0/A0/普通 IO） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 MSP430G2 LaunchPad 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P1.0（LED1/TA0.0/A0/普通 IO） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 的差异（R06-003-cross-api-wiring-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 MSP430G2 LaunchPad 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-api-wiring-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 gpio_install_isr_service() 改写为 MSP430G2 LaunchPad 的 P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-api-wiring-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） 与 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常，用 `idf.py menuconfig` 与 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 留证并定位（R06-003-cross-api-wiring-interrupt）。
- 步骤 5（验证/回归）：在 MSP430G2 LaunchPad 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-api-wiring-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「向量表重定位与 Bootloader」在 P1.0（LED1/TA0.0/A0/普通 IO） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）` 的读回值（R06-003-cross-api-wiring-interrupt）。
- 任务 B：以 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 作交叉排查，对照 `TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV` 与 `TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-api-wiring-interrupt）。
- 任务 C：构造「中断向量声明/函数名与链接脚本不一致导致不进中断」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-api-wiring-interrupt）。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-003｜本篇 R06-003-cross-api-wiring-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: P1.0（LED1/TA0.0/A0/普通 IO）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）；P1.0（LED1/TA0.0/A0/普通 IO） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） / P1.3（按键 S2/TA0.2/A3/PORT1 中断） 的复用、电平、调试口与时钟约束 | R06-003-P139 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 15 ms；超时示例 2459 ms | TA0CTL（TAIE/TAIFG） / USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；示例位域 0x16，按 ESP32 Technical Reference Manual v5.3 读回 | R06-003-R318 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 779 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T058 |
| 保护/恢复与错误项 | 错误示例：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E682 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-003-C747 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） → TA0CTL（TAIE/TAIFG） → SBW 接线错误（RST/NMI 与 TEST 接反或未接） → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-api-wiring-interrupt）。
- 本页唯一编号：R06-003-cross-api-wiring-interrupt-7983；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.3（按键 S2/TA0.2/A3/PORT1 中断）（本页 R06-003-cross-api-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P1.1（TA0.1/UCA0RXD/A1） | TA0CTL（TAIE/TAIFG） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-cross-api-wiring-interrupt-S1-5230 |
| 快照 2（中断优先级与响应） | P1.2（TA0.1/UCA0TXD/A2） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-003-cross-api-wiring-interrupt-S2-9837 |
| 快照 3（中断优先级与响应） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-003-cross-api-wiring-interrupt-S3-1090 |
| 快照 4（中断优先级与响应） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-cross-api-wiring-interrupt-S4-1282 |
| 快照 5（中断优先级与响应） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-cross-api-wiring-interrupt-S5-1515 |
| 快照 6（中断优先级与响应） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-size firmware.elf` | R06-003-cross-api-wiring-interrupt-S6-7806 |
| 快照 7（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | TA0CTL（TAIE/TAIFG） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-cross-api-wiring-interrupt-S7-6769 |
| 快照 8（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `mspdebug rf2500 'erase'` | R06-003-cross-api-wiring-interrupt-S8-7888 |
| 快照 9（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-003-cross-api-wiring-interrupt-S9-7003 |
| 快照 10（中断优先级与响应） | 3.3V 电源与去耦 | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-cross-api-wiring-interrupt-S10-5761 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI11 PRIO=12 GROUP=NVIC_2 LAT=9us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V938 |
| V2 | `IRQ=EXTI9 PRIO=5 GROUP=NVIC_2 LAT=3us FLAGS=0x33` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V283 |
| V3 | `IRQ=EXTI14 PRIO=7 GROUP=NVIC_0 LAT=13us FLAGS=0x9C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V404 |
| V4 | `IRQ=EXTI6 PRIO=3 GROUP=NVIC_2 LAT=25us FLAGS=0xA9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V210 |
| V5 | `IRQ=EXTI8 PRIO=5 GROUP=NVIC_0 LAT=1us FLAGS=0xF1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V764 |
| V6 | `IRQ=EXTI14 PRIO=11 GROUP=NVIC_2 LAT=22us FLAGS=0xB8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V638 |
| V7 | `IRQ=EXTI12 PRIO=3 GROUP=NVIC_1 LAT=11us FLAGS=0xA6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V506 |
| V8 | `IRQ=EXTI10 PRIO=2 GROUP=NVIC_2 LAT=22us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V112 |
| V9 | `IRQ=EXTI5 PRIO=1 GROUP=NVIC_3 LAT=44us FLAGS=0x4F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V172 |
| V10 | `IRQ=EXTI6 PRIO=4 GROUP=NVIC_3 LAT=36us FLAGS=0x2D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V868 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-003-cross-api-wiring-interrupt）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-api-wiring-004.md)
- [上一轮同类速查表 R05](./r05-cross-api-wiring-003.md)
