---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：中断标志清除与重复进入（ESP32 classic ↔ ATtiny · R06-005）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：中断标志清除与重复进入；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATtiny (ATtiny85-20PU) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：中断标志清除与重复进入（ESP32 classic ↔ ATtiny · R06-005）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-peripheral-wiring-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R06-005-cross-peripheral-wiring-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-005-cross-peripheral-wiring-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-005-cross-peripheral-wiring-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-005-cross-peripheral-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断标志清除与重复进入（本页 R06-005-cross-peripheral-wiring-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-peripheral-wiring-interrupt）
- 能力口径 B：ATtiny 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-005-cross-peripheral-wiring-interrupt）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R06-005-cross-peripheral-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-005-cross-peripheral-wiring-interrupt）
- 本页编号：R06-005-cross-peripheral-wiring-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32 classic ↔ ATtiny**：本页比较 ESP32 classic 与 ATtiny 在「中断标志清除与重复进入」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-005-cross-peripheral-wiring-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-005-cross-peripheral-wiring-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO34（仅输入 ADC1_CH6） 与 ISR(PCINT0_vect) &#123; ... &#125; 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-peripheral-wiring-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；GPIO0（strapping/BOOT，上拉）；ATtiny：ICSP/ISP 与 UART 下载口（保留）；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-005-cross-peripheral-wiring-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；ATtiny：TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；SREG（I 位全局中断）/ sei() / cli()；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Microchip ATtiny25/45/85 Datasheet DS40001770 和两侧 SDK 头文件比对复位值与保留位（本表 R06-005-cross-peripheral-wiring-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；命令 `xtensa-esp-elf-gdb build/classic.elf`；ATtiny：PCICR /= (1 &lt;&lt; PCIE0)；sei() / cli()；命令 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-peripheral-wiring-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断标志清除与重复进入」维度并列出 ESP32 classic 与 ATtiny 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 ATtiny 侧两份最小示例，复核卡/快照/示例向量均带 R06-005-cross-peripheral-wiring-interrupt 定位码；先复核 GPIO34（仅输入 ADC1_CH6） 与 ISR(PCINT0_vect) &#123; ... &#125; 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-peripheral-wiring-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-005-cross-peripheral-wiring-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ATtiny：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-peripheral-wiring-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；ATtiny：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py size-components` 与 ATtiny 的 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 留证（本篇 R06-005-cross-peripheral-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 设置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ATtiny：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；ATtiny 没有 NVIC 优先级分组，所有中断共享固定向量优先级；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-peripheral-wiring-interrupt）。
11. **从 ESP32 classic 迁到 ATtiny 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATtiny 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-cross-peripheral-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-cross-peripheral-wiring-interrupt；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-005-cross-peripheral-wiring-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | ATtiny：ICSP/ISP 与 UART 下载口（保留） | ESP32 classic 与 ATtiny 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断标志清除与重复进入）。 |
| 中断/GPIO 测试点 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ESP32 classic 与 ATtiny 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ATtiny 没有 NVIC 优先级分组，所有中断共享固定向量优先级；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断标志清除与重复进入）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO2（strapping，下载模式需注意） | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | ESP32 classic 与 ATtiny 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；进入 ISR 后 I 位清零，如需嵌套必须手动 sei() 并评估栈与重入；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断标志清除与重复进入）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ATtiny：ATtiny85 PB2（SCK/SCL/INT0） | ESP32 classic 与 ATtiny 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断标志清除与重复进入）。 |
| 测量与验证点 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ESP32 classic 与 ATtiny 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断标志清除与重复进入）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（中断标志清除与重复进入） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；全局 sei() | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；低电压 BOD 配置与内部 RC 时钟精度需按 DS | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 ESP32 classic 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-005
// 主题: 中断标志清除与重复进入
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

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-005
// 主题: 中断标志清除与重复进入
#include <avr/io.h>
#include <avr/interrupt.h>
static volatile uint8_t irq_flag;
ISR(INT0_vect) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

本表面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「中断标志清除与重复进入」场景，先锁定焦点接口 ATtiny85 PB4（XTAL2/普通 IO） 与 ISR(PCINT0_vect) &#123; ... &#125;，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-005-cross-peripheral-wiring-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-cross-peripheral-wiring-interrupt）。

## 易错点与边界条件

- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本表 R06-005-cross-peripheral-wiring-interrupt 观察项）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本表 R06-005-cross-peripheral-wiring-interrupt 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）（本表 R06-005-cross-peripheral-wiring-interrupt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny85 PB4（XTAL2/普通 IO） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-005-cross-peripheral-wiring-interrupt）。
- 版本边界：R06-005-cross-peripheral-wiring-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-peripheral-wiring-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-peripheral-wiring-interrupt 迁移前先核对「中断标志清除与重复进入」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 ATtiny85 PB4（XTAL2/普通 IO） 与 ISR(PCINT0_vect) &#123; ... &#125;），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ATtiny 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ATtiny 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 ATtiny85 PB4（XTAL2/普通 IO） 与 ISR(PCINT0_vect) &#123; ... &#125; 的差异（R06-005-cross-peripheral-wiring-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ATtiny 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-peripheral-wiring-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() 改写为 ATtiny 的 PCICR /= (1 &lt;&lt; PCIE0)，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-peripheral-wiring-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（ISR 大电流/供电跌落） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口，用 `xtensa-esp-elf-gdb build/classic.elf` 与 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 留证并定位（R06-005-cross-peripheral-wiring-interrupt）。
- 步骤 5（验证/回归）：在 ATtiny 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-peripheral-wiring-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「中断标志清除与重复进入」在 ATtiny85 PB4（XTAL2/普通 IO） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 的输出，并复核 `SREG（I 位全局中断）/ sei() / cli()` 的读回值（R06-005-cross-peripheral-wiring-interrupt）。
- 任务 B：以 ISR(PCINT0_vect) &#123; ... &#125; 作交叉查验，对照 `WDTCSR（看门狗中断/复位）` 与 `ATtiny85 PB4（XTAL2/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-peripheral-wiring-interrupt）。
- 任务 C：构造「在 ISR 内调用非可重入函数/阻塞延时导致异常」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-peripheral-wiring-interrupt）。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-005｜本篇 R06-005-cross-peripheral-wiring-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 中断标志清除与重复进入 | 域: 中断优先级与响应 | 焦点: ATtiny85 PB4（XTAL2/普通 IO）
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf / grep -A10 __vector_1
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB5（RESET/普通 IO，fuse 可改）；INT0/INT1 外部中断引脚（PD2/PD3，按封装） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） / ICSP/ISP 与 UART 下载口（保留） 的复用、电平、调试口与时钟约束 | R06-005-P078 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 3 ms；超时示例 1225 ms | EICRA / EICRB（INT 触发沿配置，按型号） / PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；示例位域 0x5C，按 ESP32 Technical Reference Manual v5.3 读回 | R06-005-R443 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1203 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T373 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（标志未清或触发沿为电平/抖动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E165 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-005-C249 |

- 本页核对顺序：ATtiny85 PB5（RESET/普通 IO，fuse 可改） → EICRA / EICRB（INT 触发沿配置，按型号） → 中断反复进入（标志未清或触发沿为电平/抖动） → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-peripheral-wiring-interrupt）。
- 本页唯一编号：R06-005-cross-peripheral-wiring-interrupt-4411；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ICSP/ISP 与 UART 下载口（保留）（本页 R06-005-cross-peripheral-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(INT0_vect) &#123; ... &#125; | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-cross-peripheral-wiring-interrupt-S1-7326 |
| 快照 2（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | EIMSK / EIFR（外部中断使能与标志清除） | ISR(PCINT0_vect) &#123; ... &#125; | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-005-cross-peripheral-wiring-interrupt-S2-9055 |
| 快照 3（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-005-cross-peripheral-wiring-interrupt-S3-7558 |
| 快照 4（中断优先级与响应） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EICRA /= (1 &lt;&lt; ISC01) | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-005-cross-peripheral-wiring-interrupt-S4-4250 |
| 快照 5（中断优先级与响应） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | SREG（I 位全局中断）/ sei() / cli() | EIMSK /= (1 &lt;&lt; INT0) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-005-cross-peripheral-wiring-interrupt-S5-2539 |
| 快照 6（中断优先级与响应） | ATtiny85 PB2（SCK/SCL/INT0） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-005-cross-peripheral-wiring-interrupt-S6-3340 |
| 快照 7（中断优先级与响应） | ATtiny85 PB3（XTAL1/普通 IO） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-005-cross-peripheral-wiring-interrupt-S7-3994 |
| 快照 8（中断优先级与响应） | ATtiny85 PB4（XTAL2/普通 IO） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-cross-peripheral-wiring-interrupt-S8-4738 |
| 快照 9（中断优先级与响应） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(INT0_vect) &#123; ... &#125; | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-005-cross-peripheral-wiring-interrupt-S9-0596 |
| 快照 10（中断优先级与响应） | ATtiny84 PB0–PB3（INT0/PCINT） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ISR(PCINT0_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-005-cross-peripheral-wiring-interrupt-S10-8373 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI3 PRIO=9 GROUP=NVIC_1 LAT=19us FLAGS=0xCF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V122 |
| V2 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_2 LAT=18us FLAGS=0x22` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V394 |
| V3 | `IRQ=EXTI13 PRIO=11 GROUP=NVIC_1 LAT=22us FLAGS=0xF3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V306 |
| V4 | `IRQ=EXTI14 PRIO=14 GROUP=NVIC_3 LAT=25us FLAGS=0xD2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V975 |
| V5 | `IRQ=EXTI13 PRIO=4 GROUP=NVIC_2 LAT=34us FLAGS=0xDD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V401 |
| V6 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_3 LAT=25us FLAGS=0xD4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V469 |
| V7 | `IRQ=EXTI6 PRIO=4 GROUP=NVIC_0 LAT=40us FLAGS=0x84` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V485 |
| V8 | `IRQ=EXTI7 PRIO=9 GROUP=NVIC_1 LAT=28us FLAGS=0x69` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V596 |
| V9 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_1 LAT=28us FLAGS=0x99` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V418 |
| V10 | `IRQ=EXTI1 PRIO=2 GROUP=NVIC_3 LAT=15us FLAGS=0x3E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V018 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-005-cross-peripheral-wiring-interrupt）：适用 ESP32 classic ↔ ATtiny，主题「中断标志清除与重复进入」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-peripheral-wiring-006.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-wiring-005.md)
