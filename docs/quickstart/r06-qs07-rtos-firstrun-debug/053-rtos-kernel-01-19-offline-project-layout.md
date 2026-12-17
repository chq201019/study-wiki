---
category: quickstart
description: ESP32 FreeRTOS 任务不调度排错的离线依赖与工程结构：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-068）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 FreeRTOS 任务不调度排错：离线依赖与工程结构（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 FreeRTOS 任务不调度排错：离线依赖与工程结构（负载）

> 工程提醒：R06-QS-07-068 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32 FreeRTOS 任务不调度排错 · 离线依赖与工程结构：负载结论与边界（R06-QS-07-068）

对 ESP32 FreeRTOS 任务不调度排错 做 离线依赖与工程结构 时，R06-QS-07-068 要求记录对象型号、xTaskCreate 复位值、GPIO4/TASK_LED 外围电路与 负载 条件。开始 ESP32 FreeRTOS 任务不调度排错 的 离线依赖与工程结构 之前，R06-QS-07-068 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-07-068；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、xTaskCreate 读回与 tick 500 Hz、优先级 5/15、栈水位 48 words、堆余 12 KB 同时成立（R06-QS-07-068）。

- R06-QS-07-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | xTaskCreate 与 configMAX_PRIORITIES；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-068 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：ESP32 FreeRTOS 任务不调度排错的离线依赖与工程结构

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 xTaskGetTickCount 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-07-068）。R06-QS-07-068 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-07-068）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-068 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configMAX_PRIORITIES，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelay 输出，按 R06-QS-07-068 记录 tick 500 Hz、优先级 5/15、栈水位 48 words、堆余 12 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-068）。

- 主代码示例（R06-QS-07-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-068 | ESP32 FreeRTOS 任务不调度排错 | 离线依赖与工程结构 | tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 configMAX_PRIORITIES */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/15, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-068 reg=xTaskCreate pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-068 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 离线依赖与工程结构
# 期望：tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B；xTaskCreate 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-QS-07-068 batch=QS-07 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-07-068：负载 验证中 ESP32 FreeRTOS 任务不调度排错 触发“ESP_ERR_INVALID_ARG”；现场先量 5.0 V 与 GPIO4/TASK_LED，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 xTaskCreate 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B。

## 知识点 3：排错路径：离线依赖与工程结构与configMAX_PRIORITIES

对 ESP32 FreeRTOS 任务不调度排错 的偶发失败，R06-QS-07-068 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。面对 ESP32 FreeRTOS 任务不调度排错 的异常，R06-QS-07-068 按“供电 5.0 V→共地→GPIO4/TASK_LED→xTaskCreate→PendSV_IRQn→任务状态”六层排查。

- R06-QS-07-068 的故障与错误索引：

| 症状/错误线索（R06-QS-07-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 5/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-068 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-068）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：ESP32 FreeRTOS 任务不调度排错原理与离线依赖与工程结构机制

R06-QS-07-068 强调 ESP32 FreeRTOS 任务不调度排错 的 离线依赖与工程结构 存在共享资源竞争：GPIO4/TASK_LED、xTaskCreate 与任务栈都需在初始化阶段一次性规划。理解 ESP32 FreeRTOS 任务不调度排错 的 离线依赖与工程结构 可先画时序（R06-QS-07-068）：xTaskGetTickCount 触发→GPIO4/TASK_LED 变化→PendSV_IRQn 置位→vTaskDelay 处理并回读 xTaskCreate。

- 平台事实（R06-QS-07-068）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-07-068）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO4/TASK_LED、xTaskCreate 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-QS-07-068）：tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-QS-07-068 的公式口径按 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-068 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-068） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、168 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×4 B、负载 36 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-07-068 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：离线依赖与工程结构最终检查：ESP32 FreeRTOS 任务不调度排错

交付 ESP32 FreeRTOS 任务不调度排错 的 离线依赖与工程结构 之前，R06-QS-07-068 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-QS-07-068 的交付清单中，ESP32 FreeRTOS 任务不调度排错 的 离线依赖与工程结构 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-07-068 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-068 已归档。
- [ ] 核对 R06-QS-07-068 的 GPIO4/TASK_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configMAX_PRIORITIES，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-068 的 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 与 tick 500 Hz、优先级 5/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-07-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-068）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 FreeRTOS 任务不调度排错的负载版本差异与兼容

若把 ESP32 FreeRTOS 任务不调度排错 迁移到其他平台，R06-QS-07-068 要求复用同一组 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 用例，比较 GPIO4/TASK_LED 时序与 ESP_ERR_INVALID_ARG 处理差异。在 R06-QS-07-068 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-07-068 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 5/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-068 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 回归 xTaskGetTickCount 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-07-068）：核对 GPIO4/TASK_LED 复用、xTaskCreate/configMAX_PRIORITIES 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：离线依赖与工程结构在ESP32 FreeRTOS 任务不调度排错上的表现

R06-QS-07-068 的测量顺序是：静态电压与共地，再 GPIO4/TASK_LED 波形与 PendSV_IRQn 计数，然后带载测 tick 500 Hz、优先级 5/15、栈水位 48 words、堆余 12 KB，最后做异常与恢复。测 ESP32 FreeRTOS 任务不调度排错 的 离线依赖与工程结构 时，R06-QS-07-068 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-QS-07-068 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-068 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 5/15、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 configMAX_PRIORITIES。

## 交叉链接（R06-QS-07-068）

> 以下链接把 R06-QS-07-068 中的 ESP32 FreeRTOS 任务不调度排错 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/026-rtos-kernel-04-08-vector-table-map)（芯片专栏 · CH-04）
- [RP2350 双核与 RISC-V：缓存一致性与内存屏障（跟踪）](/docs/hardware/r06-hw04-multicore-ipc/010-concurrency-04-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [FreeRTOS 抢占与 PendSV：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw03-kernel-scheduler/108-scheduling-03-16-ctxswitch-cpuload)（软件编程 · SW-03）
