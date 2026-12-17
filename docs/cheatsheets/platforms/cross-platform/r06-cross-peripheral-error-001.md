---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：定时器更新与比较中断（ESP32-C3 ↔ MSP430F5529 · R06-001）"
description: "ESP32-C3 ↔ MSP430F5529 错误码速查表：定时器更新与比较中断；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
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
sheet_type: "错误码"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：定时器更新与比较中断（ESP32-C3 ↔ MSP430F5529 · R06-001）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-peripheral-error-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529（本页 R06-001-cross-peripheral-error-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-001-cross-peripheral-error-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-001-cross-peripheral-error-interrupt）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-001-cross-peripheral-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：定时器更新与比较中断（本页 R06-001-cross-peripheral-error-interrupt）
- 能力口径 A：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-peripheral-error-interrupt）
- 能力口径 B：MSP430F5529 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-001-cross-peripheral-error-interrupt）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R06-001-cross-peripheral-error-interrupt）
- 核验日期：2026-12-17（本页 R06-001-cross-peripheral-error-interrupt）
- 本页编号：R06-001-cross-peripheral-error-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ MSP430F5529**：本页比较 ESP32-C3 与 MSP430F5529 在「定时器更新与比较中断」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-peripheral-error-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-peripheral-error-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 与 __bis_SR_register(GIE) 分别来自两侧，不能混用外设实例名（本篇 R06-001-cross-peripheral-error-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；GPIO8（strapping，I2C SDA 常用）；MSP430F5529：P2.0–P2.7（PORT2 中断/GPIO/外设）；RST/NMI（SBW 调试数据）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-001-cross-peripheral-error-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；MSP430F5529：SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）；TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-001-cross-peripheral-error-interrupt）。
5. **API/命令与工具链对照**：ESP32-C3：gpio_isr_handler_add()；gpio_isr_handler_remove()；命令 `idf.py size`；MSP430F5529：TA0CCTL0 /= CCIE; TA0CTL /= TAIE;；__bis_SR_register(GIE)；命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-cross-peripheral-error-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「定时器更新与比较中断」维度并列出 ESP32-C3 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 MSP430F5529 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-peripheral-error-interrupt 定位码；设定前核对 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 与 __bis_SR_register(GIE) 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-cross-peripheral-error-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-cross-peripheral-error-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-C3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；MSP430F5529：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-001-cross-peripheral-error-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-C3：E (log) gpio: gpio_set_level: GPIO output not enabled；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；MSP430F5529：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；P1IFG 未清零导致中断反复进入；中断向量声明/函数名与链接脚本不一致导致不进中断；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py menuconfig` 与 MSP430F5529 的 `msp430-size firmware.elf` 留证（本篇 R06-001-cross-peripheral-error-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ESP32-C3 为 RISC-V 单核 160 MHz，使用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 设定触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；MSP430F5529：Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；ISR 内防止长耗时与阻塞，耗时任务交给主循环/任务；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-peripheral-error-interrupt）。
11. **从 ESP32-C3 迁到 MSP430F5529 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-peripheral-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-peripheral-error-interrupt；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，MSP430F5529 根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-peripheral-error-interrupt）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | ESP32-C3：E (log) gpio: gpio_set_level: GPIO output not enabled | MSP430F5529：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | ESP32-C3 与 MSP430F5529 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（定时器更新与比较中断）。 |
| 时钟/时基错误 | ESP32-C3：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | MSP430F5529：P1IFG 未清零导致中断反复进入 | ESP32-C3 与 MSP430F5529 的差异：ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（定时器更新与比较中断）。 |
| 栈/异常崩溃 | ESP32-C3：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | MSP430F5529：中断向量声明/函数名与链接脚本不一致导致不进中断 | ESP32-C3 与 MSP430F5529 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；MSP430F5529 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（定时器更新与比较中断）。 |
| 看门狗复位 | ESP32-C3：configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | MSP430F5529：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | ESP32-C3 与 MSP430F5529 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（定时器更新与比较中断）。 |
| 任务/调度错误 | ESP32-C3：中断反复进入（未清 GPIO_STATUS 或外设中断标志） | MSP430F5529：在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | ESP32-C3 与 MSP430F5529 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（定时器更新与比较中断）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（定时器更新与比较中断） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；C3 低功耗电流与 GPIO 保持配置需按 TRM 设置 | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；USB 挂起与唤醒需配置 PMM/系统时钟 | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 ESP32-C3 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-001
// 主题: 定时器更新与比较中断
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
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-001
// 主题: 定时器更新与比较中断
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

围绕 ESP32-C3 ↔ MSP430F5529 的「定时器更新与比较中断」，先在实板或仿真中复验 WDTCTL（WDTIE/WDTIFG，间隔模式中断），再对照 __bis_SR_register(GIE) 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-001-cross-peripheral-error-interrupt）。 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-peripheral-error-interrupt）。

## 易错点与边界条件

- PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）（本表 R06-001-cross-peripheral-error-interrupt 观察项）。
- P1IFG 未清零导致中断反复进入（本表 R06-001-cross-peripheral-error-interrupt 观察项）。
- 中断向量声明/函数名与链接脚本不一致导致不进中断（本表 R06-001-cross-peripheral-error-interrupt 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 WDTCTL（WDTIE/WDTIFG，间隔模式中断） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-001-cross-peripheral-error-interrupt）。
- 版本边界：R06-001-cross-peripheral-error-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-peripheral-error-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-peripheral-error-interrupt 迁移前先核对「定时器更新与比较中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 WDTCTL（WDTIE/WDTIFG，间隔模式中断） 与 __bis_SR_register(GIE)），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 WDTCTL（WDTIE/WDTIFG，间隔模式中断） 与 __bis_SR_register(GIE) 的差异（R06-001-cross-peripheral-error-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-peripheral-error-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 gpio_isr_handler_add() 改写为 MSP430F5529 的 TA0CCTL0 /= CCIE; TA0CTL /= TAIE;，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-peripheral-error-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) gpio: gpio_set_level: GPIO output not enabled 与 PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW），用 `idf.py size` 与 `msp430-objcopy -O ihex firmware.elf firmware.hex` 留证并定位（R06-001-cross-peripheral-error-interrupt）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-peripheral-error-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「定时器更新与比较中断」在 WDTCTL（WDTIE/WDTIFG，间隔模式中断） 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并复核 `TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV` 的读回值（R06-001-cross-peripheral-error-interrupt）。
- 任务 B：以 __bis_SR_register(GIE) 作交叉核对，对照 `TA0CTL（TAIE/TAIFG）` 与 `逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-peripheral-error-interrupt）。
- 任务 C：构造「mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-peripheral-error-interrupt）。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：中断优先级与响应（交叉五类）｜R06-001｜本篇 R06-001-cross-peripheral-error-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 定时器更新与比较中断 | 域: 中断优先级与响应 | 焦点: WDTCTL（WDTIE/WDTIFG，间隔模式中断）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A10 PORT1
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST/NMI（SBW 调试数据）；P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） / P2.0–P2.7（PORT2 中断/GPIO/外设） 的复用、电平、调试口与时钟约束 | R06-001-P213 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 19 ms；超时示例 120 ms | WDTCTL（WDTIE/WDTIFG，间隔模式中断） / P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；示例位域 0x53，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-001-R720 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1052 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T584 |
| 保护/恢复与错误项 | 错误示例：在 LPM3 下使用 SMCLK 驱动定时器导致中断不来；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E892 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | ESP32-C3 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-001-C603 |

- 本页核对顺序：RST/NMI（SBW 调试数据） → WDTCTL（WDTIE/WDTIFG，间隔模式中断） → 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 → `mspdebug tilib 'erase'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-peripheral-error-interrupt）。
- 本页唯一编号：R06-001-cross-peripheral-error-interrupt-7954；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P2.0–P2.7（PORT2 中断/GPIO/外设）（本页 R06-001-cross-peripheral-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO/外设） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `mspdebug tilib 'erase'` | R06-001-cross-peripheral-error-interrupt-S1-2757 |
| 快照 2（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO/外设） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-001-cross-peripheral-error-interrupt-S2-8493 |
| 快照 3（中断优先级与响应） | RST/NMI（SBW 调试数据） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-001-cross-peripheral-error-interrupt-S3-9939 |
| 快照 4（中断优先级与响应） | TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-cross-peripheral-error-interrupt-S4-0488 |
| 快照 5（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-size firmware.elf` | R06-001-cross-peripheral-error-interrupt-S5-3169 |
| 快照 6（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | TA0CTL（TAIE/TAIFG） | __interrupt void TIMER0_A0_ISR(void) | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'prog firmware.elf'` | R06-001-cross-peripheral-error-interrupt-S6-4097 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `mspdebug tilib 'erase'` | R06-001-cross-peripheral-error-interrupt-S7-2875 |
| 快照 8（中断优先级与响应） | 3.3V 电源与去耦 | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-001-cross-peripheral-error-interrupt-S8-9747 |
| 快照 9（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO/外设） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-001-cross-peripheral-error-interrupt-S9-8724 |
| 快照 10（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO/外设） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-cross-peripheral-error-interrupt-S10-4031 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=14 GROUP=NVIC_2 LAT=20us FLAGS=0x1A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V829 |
| V2 | `IRQ=EXTI11 PRIO=5 GROUP=NVIC_3 LAT=45us FLAGS=0x8E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V020 |
| V3 | `IRQ=EXTI14 PRIO=10 GROUP=NVIC_2 LAT=47us FLAGS=0x83` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V852 |
| V4 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_2 LAT=9us FLAGS=0x80` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V919 |
| V5 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_0 LAT=37us FLAGS=0x09` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V459 |
| V6 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_0 LAT=6us FLAGS=0x6B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V519 |
| V7 | `IRQ=EXTI12 PRIO=3 GROUP=NVIC_1 LAT=32us FLAGS=0x20` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V411 |
| V8 | `IRQ=EXTI8 PRIO=6 GROUP=NVIC_3 LAT=19us FLAGS=0x11` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V262 |
| V9 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_0 LAT=1us FLAGS=0x83` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V742 |
| V10 | `IRQ=EXTI11 PRIO=9 GROUP=NVIC_0 LAT=36us FLAGS=0x15` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V502 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-001-cross-peripheral-error-interrupt）：适用 ESP32-C3 ↔ MSP430F5529，主题「定时器更新与比较中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-peripheral-error-002.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-error-001.md)
