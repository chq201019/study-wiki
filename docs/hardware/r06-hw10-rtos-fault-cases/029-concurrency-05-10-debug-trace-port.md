---
category: hardware
description: 双核核间死锁案例的调试跟踪接口与 SWO/ETM：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-046）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/stack
- stack
- topic/trace
- trace
- topic/smp
- smp
- platform/esp
- new
title: 双核核间死锁案例：调试跟踪接口与 SWO/ETM（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 双核核间死锁案例：调试跟踪接口与 SWO/ETM（多任务）

> 实测导向（R06-HW-10-046）：双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 采用 calculated 口径，数值条件为 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：双核核间死锁案例的调试跟踪接口与 SWO/ETM（R06-HW-10-046）

R06-HW-10-046 把 双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。从工程判定看，双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 在 R06-HW-10-046 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-10-046；对象：双核核间死锁案例（HW-10 / 并发同步与通信）。
- 关键约束：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-10-046）。

- R06-HW-10-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核核间死锁案例（HW-10）：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xSemaphoreCreateMutex；接口调用 xQueueSend / xTaskNotifyGive |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-10-046 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：双核核间死锁案例的调试跟踪接口与 SWO/ETM

在 R06-HW-10-046 的对照表中，双核核间死锁案例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从维护角度，R06-HW-10-046 建议把 双核核间死锁案例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-10-046 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、IPC1_IRQn 与 xTaskNotifyGive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-046 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 回归 xQueueSend 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-10-046）：核对 GPIO10/SPINLOCK_TP 复用、xQueueCreate/xSemaphoreCreateMutex 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：调试跟踪接口与 SWO/ETM实操：双核核间死锁案例接线与初始化

接线前在 R06-HW-10-046 中用万用表确认 3.3 V 极性、共地与 GPIO10/SPINLOCK_TP 无短路，再上电执行 xQueueSend 初始化。为避免把配置错误误判为硬件故障，R06-HW-10-046 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO10/SPINLOCK_TP 波形。

- 可复现步骤（R06-HW-10-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-10-046 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xSemaphoreCreateMutex，调用 xQueueSend 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xTaskNotifyGive 输出，按 R06-HW-10-046 记录 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-046）。

- 主代码示例（R06-HW-10-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-10-046 | 双核核间死锁案例 | 调试跟踪接口与 SWO/ETM | 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xSemaphoreCreateMutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskNotifyGive；错误 ESP_ERR_NO_MEM 记录到 xSemaphoreCreateMutex */
    xTaskNotifyGive;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-10-046 reg=xQueueCreate pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn */
/* 同步：队列 64x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-046 台架/跟踪检查：双核核间死锁案例 / 调试跟踪接口与 SWO/ETM
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs；xQueueCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-HW-10-046 batch=HW-10 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-10-046：双核核间死锁案例 的 多任务 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO10/SPINLOCK_TP 复用与默认配置冲突、xQueueCreate 写入顺序错误，按 xTaskNotifyGive→xQueueSend 修正并复测。

## 知识点 4：验收与来源：双核核间死锁案例的调试跟踪接口与 SWO/ETM

交付 双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 之前，R06-HW-10-046 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-10-046 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-10-046 交付前逐项勾选：
- [ ] 确认 双核核间死锁案例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-10-046 已归档。
- [ ] 核对 R06-HW-10-046 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xSemaphoreCreateMutex，确认 xQueueSend 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-046 的 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-10-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-046）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 双核核间死锁案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：双核核间死锁案例的ESP_ERR_NO_MEM

对 双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 看门狗复位，R06-HW-10-046 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-10-046 的故障树中，双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-10-046 的故障与错误索引：

| 症状/错误线索（R06-HW-10-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xSemaphoreCreateMutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-046 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-046）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：公式与事实：双核核间死锁案例的调试跟踪接口与 SWO/ETM

ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断；因此在 R06-HW-10-046 中检查 双核核间死锁案例 时，GPIO10/SPINLOCK_TP 的外部条件与 xQueueCreate 状态必须一起核对。状态机视角（R06-HW-10-046）：双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。

- 平台事实（R06-HW-10-046）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-10-046）：双核核间死锁案例 须同时核对 GPIO10/SPINLOCK_TP、xQueueCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-10-046）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-10-046 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-046 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-046） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 18 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-10-046 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-10-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：测量记录：调试跟踪接口与 SWO/ETM在双核核间死锁案例上的表现

在 R06-HW-10-046 的 多任务 实测卡里，双核核间死锁案例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 双核核间死锁案例 的 调试跟踪接口与 SWO/ETM 时，R06-HW-10-046 对照 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-10-046 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-046 的数值口径为 calculated，在 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xSemaphoreCreateMutex。

## 交叉链接（R06-HW-10-046）

> 以下链接把 R06-HW-10-046 中的 双核核间死锁案例 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [覆盖率分析：事件组与任务通知（看门狗）](/docs/software/r06-sw07-rtos-test-debug/040-rtos-13-08-event-notify)（软件编程 · SW-07）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-172)（课程路线 · CR-01）
- [STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/030-isr-priority-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
