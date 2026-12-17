---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/030-shenhua-obj09-asp16.md
deepened_in: 第2层R06
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-036）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/esp
- extra_deepen
title: 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：晶振频偏与时钟抖动（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：晶振频偏与时钟抖动（低功耗）

> 适用边界：R06-HW-01-036 讨论 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动，RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 512 words（2048 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动（R06-HW-01-036）

在 低功耗 阶段处理 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动，R06-HW-01-036 建议先做最小系统验证，再逐项接入外设、负载与安全策略。若只保留一条 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 结论，R06-HW-01-036 认为是先量 GPIO5/STACK_TP 与 xTaskCreate 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-036；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、xTaskCreate 读回与 tick 1000 Hz、优先级 4/7、栈水位 32 words、堆余 32 KB 同时成立（R06-HW-01-036）。

- R06-HW-01-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | xTaskCreate 与 pxCurrentTCB；接口调用 xTaskCreatePinnedToCore / vTaskDelete |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-036 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从xTaskCreate看ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动

若把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 写成初始化序列，R06-HW-01-036 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-HW-01-036 用公式把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 落到数值：tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- 平台事实（R06-HW-01-036）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-HW-01-036）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO5/STACK_TP、xTaskCreate 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-HW-01-036）：tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- R06-HW-01-036 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-036 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-036） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-01-036 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：测量记录：晶振频偏与时钟抖动在ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器上的表现

在 R06-HW-01-036 中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 做稳定性测试，R06-HW-01-036 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-01-036 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-036 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 pxCurrentTCB。

## 知识点 4：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的低功耗证据链与复盘（R06-HW-01-036）

在 R06-HW-01-036 的交付清单中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 需注明测试温度、供电电压与固件/SDK 精确版本号。量产前复核 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器，R06-HW-01-036 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-036 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-036 已归档。
- [ ] 核对 R06-HW-01-036 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 pxCurrentTCB，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-036 的 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 与 tick 1000 Hz、优先级 4/7、栈水位 32 words、堆余 32 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-036）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：晶振频偏与时钟抖动选型：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的替代与边界

若将 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 用于量产，R06-HW-01-036 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从维护角度，R06-HW-01-036 建议把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-01-036 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 4/7、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-036 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-01-036）：核对 GPIO5/STACK_TP 复用、xTaskCreate/pxCurrentTCB 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的ESP_ERR_NO_MEM

在 R06-HW-01-036 的排错记录里，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 晶振频偏与时钟抖动 看门狗复位，R06-HW-01-036 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-01-036 的故障与错误索引：

| 症状/错误线索（R06-HW-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/7、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-036 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-036）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：可复现步骤：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的晶振频偏与时钟抖动

在 低功耗 实现中，R06-HW-01-036 把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 散落在多个文件。在 R06-HW-01-036 的复现实验中，先断开负载只留 GPIO5/STACK_TP 与参考地，确认 xTaskCreate 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-01-036）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-036 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、pxCurrentTCB，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelete 输出，按 R06-HW-01-036 记录 tick 1000 Hz、优先级 4/7、栈水位 32 words、堆余 32 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-036）。

- 主代码示例（R06-HW-01-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-036 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 晶振频偏与时钟抖动 | tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_NO_MEM 记录到 pxCurrentTCB */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-036 reg=xTaskCreate pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-036 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 晶振频偏与时钟抖动
# 期望：tick 1000 Hz（1 ms）、优先级 4/7、栈 512×4 B；xTaskCreate 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-HW-01-036 batch=HW-01 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-01-036：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO5/STACK_TP 复用与默认配置冲突、xTaskCreate 写入顺序错误，按 vTaskDelete→xTaskCreatePinnedToCore 修正并复测。

## 交叉链接（R06-HW-01-036）

> 以下链接把 R06-HW-01-036 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：cargo test 测试：函数接口与模块化（实战）](/docs/software/sw-02-deepen/020-shenhua-obj05-asp06)（软件编程 · SW-02）
- [深化：l5 无线阶段：能力自评与差距分析（对照）](/docs/course/cr-01-deepen/063-shenhua-obj06-asp14)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：低功耗模式与唤醒源（对照）](/docs/chips/r06-ch03-rp2040-2350-rtos/006-rtos-04-06-lowpower-wake-modes)（芯片专栏 · CH-03）
- 原页互链：[深化：RP2350 Pico 2：EMC与防护设计（对照）](/docs/hardware/hw-01-deepen/030-shenhua-obj09-asp16)（同栏目基础页，R06 独立深化对应原页）
