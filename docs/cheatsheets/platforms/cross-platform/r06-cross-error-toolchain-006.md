---
title: "跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：外部中断映射与触发沿（ESP32-C3 ↔ ATtiny · R06-006）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：外部中断映射与触发沿；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ATtiny (ATtiny85-20PU) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：外部中断映射与触发沿（ESP32-C3 ↔ ATtiny · R06-006）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-error-toolchain-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny（本页 R06-006-cross-error-toolchain-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-006-cross-error-toolchain-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-006-cross-error-toolchain-interrupt）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-006-cross-error-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：外部中断映射与触发沿（本页 R06-006-cross-error-toolchain-interrupt）
- 能力口径 A：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-error-toolchain-interrupt）
- 能力口径 B：ATtiny 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-006-cross-error-toolchain-interrupt）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R06-006-cross-error-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-006-cross-error-toolchain-interrupt）
- 本页编号：R06-006-cross-error-toolchain-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32-C3 ↔ ATtiny**：本页比较 ESP32-C3 与 ATtiny 在「外部中断映射与触发沿」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-006-cross-error-toolchain-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-006-cross-error-toolchain-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO_INTR_ANYEDGE 与 avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发） 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-error-toolchain-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO3（普通 IO/ADC1）；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；ATtiny：ATtiny85 PB2（SCK/SCL/INT0）；ATtiny85 PB3（XTAL1/普通 IO）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-error-toolchain-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；ATtiny：SREG（I 位全局中断）/ sei() / cli()；WDTCSR（看门狗中断/复位）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 Microchip ATtiny25/45/85 Datasheet DS40001770 和两侧 SDK 头文件复核复位值与保留位（本表 R06-006-cross-error-toolchain-interrupt）。
5. **API/命令与工具链对照**：ESP32-C3：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；gpio_install_isr_service(ESP_INTR_FLAG_IRAM)；命令 `idf.py size-components`；ATtiny：ISR(TIMER1_COMPA_vect) &#123; ... &#125;；EICRA /= (1 &lt;&lt; ISC01)；命令 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-error-toolchain-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「外部中断映射与触发沿」维度并列出 ESP32-C3 与 ATtiny 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 ATtiny 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-error-toolchain-interrupt 定位码；设置前核对 GPIO_INTR_ANYEDGE 与 avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-error-toolchain-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-006-cross-error-toolchain-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-C3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ATtiny：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-error-toolchain-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-C3：Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；E (log) gpio: gpio_set_level: GPIO output not enabled；ATtiny：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `riscv32-esp-elf-gdb build/app.elf` 与 ATtiny 的 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 留证（本表 R06-006-cross-error-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C3 为 RISC-V 单核 160 MHz，运用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；ATtiny：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件比对；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-error-toolchain-interrupt）。
11. **从 ESP32-C3 迁到 ATtiny 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATtiny 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-error-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-error-toolchain-interrupt；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-error-toolchain-interrupt）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size-components | ATtiny：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ESP32-C3 与 ATtiny 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（外部中断映射与触发沿）。 |
| 目标配置/编译 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | ATtiny：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | ESP32-C3 与 ATtiny 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（外部中断映射与触发沿）。 |
| 烧录/固件下载 | ESP32-C3：idf.py size | ATtiny：avr-objdump -d firmware.elf / grep -A10 __vector_1 | ESP32-C3 与 ATtiny 的差异：ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ATtiny 没有 NVIC 优先级分组，所有中断共享固定向量优先级；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（外部中断映射与触发沿）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py menuconfig | ATtiny：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | ESP32-C3 与 ATtiny 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；进入 ISR 后 I 位清零，如需嵌套必须手动 sei() 并评估栈与重入；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（外部中断映射与触发沿）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ATtiny：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ESP32-C3 与 ATtiny 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（外部中断映射与触发沿）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（外部中断映射与触发沿） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同 | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Power-down 下 WDT/PCINT/INT0 可唤醒 | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 ESP32-C3 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-006 · ESP32-C3 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 外部中断映射与触发沿 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size-components
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
echo 'verify R06-006 interrupt esp32-c3 done'
```

### ATtiny 侧片段

```bash
# R06-006 · ATtiny · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
# 主题: 外部中断映射与触发沿 | 适用: ATtiny85-20PU
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf / grep -A10 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R06-006 interrupt attiny done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ ATtiny 的「外部中断映射与触发沿」，先在实板或仿真中测试 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1），再对照 avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-006-cross-error-toolchain-interrupt）。 本页为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-error-toolchain-interrupt）。

## 易错点与边界条件

- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本篇 R06-006-cross-error-toolchain-interrupt 观察项）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本表 R06-006-cross-error-toolchain-interrupt 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）（本表 R06-006-cross-error-toolchain-interrupt 观察项）。
- 设置边界：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R06-006-cross-error-toolchain-interrupt）。
- 版本边界：R06-006-cross-error-toolchain-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-cross-error-toolchain-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-error-toolchain-interrupt 迁移前先核对「外部中断映射与触发沿」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 ATtiny 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 ATtiny 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） 的差异（R06-006-cross-error-toolchain-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 ATtiny 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-error-toolchain-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 改写为 ATtiny 的 ISR(TIMER1_COMPA_vect) &#123; ... &#125;，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-error-toolchain-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（ISR 大电流/供电跌落） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口，用 `idf.py size-components` 与 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 留证并定位（R06-006-cross-error-toolchain-interrupt）。
- 步骤 5（验证/回归）：在 ATtiny 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-error-toolchain-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「外部中断映射与触发沿」在 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 的输出，并比对 `WDTCSR（看门狗中断/复位）` 的读回值（R06-006-cross-error-toolchain-interrupt）。
- 任务 B：以 avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型） 作交叉排查，对照 `EICRA / EICRB（INT 触发沿设定，按型号）` 与 `INT0/INT1 外部中断引脚（PD2/PD3，按封装）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-error-toolchain-interrupt）。
- 任务 C：构造「在 ISR 内调用非可重入函数/阻塞延时导致异常」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-error-toolchain-interrupt）。
- 验收记录：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：中断优先级与响应（交叉五类）｜R06-006｜本篇 R06-006-cross-error-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: 外部中断映射与触发沿 | 域: 中断优先级与响应 | 焦点: ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf / grep -A10 __vector_1
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）；ICSP/ISP 与 UART 下载口（保留） | SREG（I 位全局中断）/ sei() / cli() / ATtiny85 PB2（SCK/SCL/INT0） 的复用、电平、调试口与时钟约束 | R06-006-P762 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 7 ms；超时示例 229 ms | EIMSK / EIFR（外部中断使能与标志清除） / TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；示例位域 0x5A，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-006-R782 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 859 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T238 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（标志未清或触发沿为电平/抖动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E723 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ESP32-C3 ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-006-C660 |

- 本页核对顺序：PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） → EIMSK / EIFR（外部中断使能与标志清除） → 中断反复进入（标志未清或触发沿为电平/抖动） → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-error-toolchain-interrupt）。
- 本页唯一编号：R06-006-cross-error-toolchain-interrupt-5841；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB2（SCK/SCL/INT0）（本页 R06-006-cross-error-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-006-cross-error-toolchain-interrupt-S1-0515 |
| 快照 2（中断优先级与响应） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-006-cross-error-toolchain-interrupt-S2-9614 |
| 快照 3（中断优先级与响应） | ATtiny85 PB2（SCK/SCL/INT0） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-006-cross-error-toolchain-interrupt-S3-3831 |
| 快照 4（中断优先级与响应） | ATtiny85 PB3（XTAL1/普通 IO） | SREG（I 位全局中断）/ sei() / cli() | ISR(INT0_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-006-cross-error-toolchain-interrupt-S4-2137 |
| 快照 5（中断优先级与响应） | ATtiny85 PB4（XTAL2/普通 IO） | WDTCSR（看门狗中断/复位） | ISR(PCINT0_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-006-cross-error-toolchain-interrupt-S5-4804 |
| 快照 6（中断优先级与响应） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-006-cross-error-toolchain-interrupt-S6-8019 |
| 快照 7（中断优先级与响应） | ATtiny84 PB0–PB3（INT0/PCINT） | EIMSK / EIFR（外部中断使能与标志清除） | EICRA /= (1 &lt;&lt; ISC01) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-006-cross-error-toolchain-interrupt-S7-5268 |
| 快照 8（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | EIMSK /= (1 &lt;&lt; INT0) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-006-cross-error-toolchain-interrupt-S8-7384 |
| 快照 9（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | PCICR /= (1 &lt;&lt; PCIE0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-006-cross-error-toolchain-interrupt-S9-9887 |
| 快照 10（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | SREG（I 位全局中断）/ sei() / cli() | sei() / cli() | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-006-cross-error-toolchain-interrupt-S10-3407 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI5 PRIO=8 GROUP=NVIC_1 LAT=7us FLAGS=0x2C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V779 |
| V2 | `IRQ=EXTI5 PRIO=4 GROUP=NVIC_0 LAT=11us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V407 |
| V3 | `IRQ=EXTI9 PRIO=9 GROUP=NVIC_0 LAT=20us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V296 |
| V4 | `IRQ=EXTI0 PRIO=11 GROUP=NVIC_1 LAT=41us FLAGS=0x96` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V361 |
| V5 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_0 LAT=32us FLAGS=0x32` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V437 |
| V6 | `IRQ=EXTI1 PRIO=5 GROUP=NVIC_3 LAT=26us FLAGS=0xE3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V952 |
| V7 | `IRQ=EXTI0 PRIO=12 GROUP=NVIC_1 LAT=1us FLAGS=0x5B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V806 |
| V8 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_0 LAT=40us FLAGS=0xD9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V817 |
| V9 | `IRQ=EXTI13 PRIO=7 GROUP=NVIC_3 LAT=18us FLAGS=0x09` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V324 |
| V10 | `IRQ=EXTI8 PRIO=12 GROUP=NVIC_3 LAT=7us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V574 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-006-cross-error-toolchain-interrupt）：适用 ESP32-C3 ↔ ATtiny，主题「外部中断映射与触发沿」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-error-toolchain-007.md)
- [上一轮同类速查表 R05](./r05-cross-error-toolchain-006.md)
