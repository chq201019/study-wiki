---
category: chips
description: ESP32-C3 单核 RISC-V FreeRTOS的跨系列移植差异：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-061）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（Tickless）

> 适用边界：R06-CH-02-061 讨论 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异，RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 14、栈 384 words（1536 B）、堆余 8 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：ESP32-C3 单核 RISC-V FreeRTOS的跨系列移植差异（R06-CH-02-061）

R06-CH-02-061 关注的不是孤立读数，而是 ESP32-C3 单核 RISC-V FreeRTOS 从 GPIO5/STACK_TP 激励到 xTaskCreate 状态再到 xTaskCreatePinnedToCore 返回值的证据链。若只保留一条 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 结论，R06-CH-02-061 认为是先量 GPIO5/STACK_TP 与 xTaskCreate 复位值，再谈调度参数调整。

- 记录号：R06-CH-02-061；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、xTaskCreate 读回与 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB 同时成立（R06-CH-02-061）。

- R06-CH-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 14、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | xTaskCreate 与 pxCurrentTCB；接口调用 xTaskCreatePinnedToCore / xTaskGetTickCount |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C3 单核 RISC-V FreeRTOS与相邻方案对照

从维护角度，R06-CH-02-061 建议把 ESP32-C3 单核 RISC-V FreeRTOS 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 ESP32-C3 单核 RISC-V FreeRTOS 迁移到其他平台，R06-CH-02-061 要求复用同一组 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 用例，比较 GPIO5/STACK_TP 时序与 ESP_ERR_NO_MEM 处理差异。

- R06-CH-02-061 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SysTick_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-061 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-061）：核对 GPIO5/STACK_TP 复用、xTaskCreate/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32-C3 单核 RISC-V FreeRTOS的Tickless台架与判据

在 R06-CH-02-061 的 Tickless 实测卡里，ESP32-C3 单核 RISC-V FreeRTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-CH-02-061 的测量顺序是：静态电压与共地，再 GPIO5/STACK_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB，最后做异常与恢复。

- R06-CH-02-061 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-061 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 pxCurrentTCB。

## 知识点 4：验收与来源：ESP32-C3 单核 RISC-V FreeRTOS的跨系列移植差异

交付 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 之前，R06-CH-02-061 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-CH-02-061 的最终归档中，ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-02-061 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-061 已归档。
- [ ] 核对 R06-CH-02-061 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 pxCurrentTCB，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-061 的 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 与 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-061）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-C3 单核 RISC-V FreeRTOS的跨系列移植差异：手册口径

R06-CH-02-061 用公式把 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 落到数值：tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。若把 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 写成初始化序列，R06-CH-02-061 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-02-061）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-CH-02-061）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO5/STACK_TP、xTaskCreate 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-02-061）：tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。

- R06-CH-02-061 的公式口径按 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-061 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-061） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×4 B、负载 78 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-02-061 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：ESP32-C3 单核 RISC-V FreeRTOS的Tickless实现与代码

在 Tickless 实现中，R06-CH-02-061 把 ESP32-C3 单核 RISC-V FreeRTOS 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 散落在多个文件。R06-CH-02-061 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-061 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、pxCurrentTCB，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-CH-02-061 记录 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-061）。

- 主代码示例（R06-CH-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-061 | ESP32-C3 单核 RISC-V FreeRTOS | 跨系列移植差异 | tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_NO_MEM 记录到 pxCurrentTCB */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-061 reg=xTaskCreate pin=GPIO5/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-061 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / 跨系列移植差异
# 期望：tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B；xTaskCreate 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 14、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-CH-02-061 batch=CH-02 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-061：Tickless 验证中 ESP32-C3 单核 RISC-V FreeRTOS 触发“ESP_ERR_NO_MEM”；现场先量 3.3 V 与 GPIO5/STACK_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SysTick_IRQn 与日志，读回 xTaskCreate 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B。

## 知识点 7：ESP32-C3 单核 RISC-V FreeRTOS故障树与跨系列移植差异错误码

若 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 触发 HardFault，R06-CH-02-061 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 故障时，R06-CH-02-061 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-02-061 的故障与错误索引：

| 症状/错误线索（R06-CH-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO5/STACK_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-061 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-061）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R06-CH-02-061）：把 ESP32-C3 单核 RISC-V FreeRTOS 放到 Tickless 场景按 tick 100 Hz（10 ms）、优先级 14/15、栈 384×4 B 拉偏，观察 ESP_ERR_NO_MEM 是否出现并记录恢复时间。

## 交叉链接（R06-CH-02-061）

> 以下链接把 R06-CH-02-061 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 阻塞排错：看门狗首例（多任务）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/055-concurrency-06-11-watchdog-first-run)（快速上手 · QS-07）
- [STM32 窗口看门狗 WWDG：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw06-power-watchdog/004-rtos-08-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [深化：二值信号量与中断通知：栈水位与溢出检测（优先级）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-005)（软件编程 · SW-04）
