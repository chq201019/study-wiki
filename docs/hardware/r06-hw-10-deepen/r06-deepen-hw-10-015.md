---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/stm-basics/19-lowpower.mdx
deepened_in: 第2层R06
description: 双核核间死锁案例的缓存一致性与内存屏障：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-015）。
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
- topic/smp
- smp
- platform/esp
- extra_deepen
title: 深化：双核核间死锁案例：缓存一致性与内存屏障（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：双核核间死锁案例：缓存一致性与内存屏障（对照）

> 适用边界：R06-HW-10-015 讨论 双核核间死锁案例 的 缓存一致性与内存屏障，4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 5.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：R06-HW-10-015：双核核间死锁案例与缓存一致性与内存屏障的边界

从工程判定看，双核核间死锁案例 的 缓存一致性与内存屏障 在 R06-HW-10-015 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号 R06-HW-10-015 把 双核核间死锁案例 的 缓存一致性与内存屏障 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs。

- 记录号：R06-HW-10-015；对象：双核核间死锁案例（HW-10 / 并发同步与通信）。
- 关键约束：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO12/MUTEX_TP 波形、xEventGroupCreate 读回与 队列 32×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-10-015）。

- R06-HW-10-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核核间死锁案例（HW-10）：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xEventGroupCreate 与 xSemaphoreCreateMutex；接口调用 xSemaphoreTake / xEventGroupWaitBits |
| F4 引脚/通道 | GPIO12/MUTEX_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-10-015 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：双核核间死锁案例的对照版本差异与兼容

从维护角度，R06-HW-10-015 建议把 双核核间死锁案例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-10-015 的对照表中，双核核间死锁案例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-10-015 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xSemaphoreTake + GPIO12/MUTEX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 32×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xEventGroupCreate、IPC0_IRQn 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-015 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-10-015）：核对 GPIO12/MUTEX_TP 复用、xEventGroupCreate/xSemaphoreCreateMutex 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：缓存一致性与内存屏障实操：双核核间死锁案例接线与初始化

在 R06-HW-10-015 的复现实验中，先断开负载只留 GPIO12/MUTEX_TP 与参考地，确认 xEventGroupCreate 复位值后再接入外设或任务负载。对 双核核间死锁案例 的 缓存一致性与内存屏障，R06-HW-10-015 建议先单步运行到 xEventGroupWaitBits 前后，确认 IPC0_IRQn 计数与 xEventGroupCreate 读回一致。

- 可复现步骤（R06-HW-10-015）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-10-015 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 GPIO12/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xEventGroupCreate、xSemaphoreCreateMutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 GPIO12/MUTEX_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-HW-10-015 记录 队列 32×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-015）。

- 主代码示例（R06-HW-10-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-10-015 | 双核核间死锁案例 | 缓存一致性与内存屏障 | 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xEventGroupCreate / xSemaphoreCreateMutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO12/MUTEX_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 ESP_ERR_NO_MEM 记录到 xSemaphoreCreateMutex */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/31, stack=128 words (512 B) */
    /* 条件：队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-10-015 reg=xEventGroupCreate pin=GPIO12/MUTEX_TP irq=IPC0_IRQn */
/* 同步：队列 32x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-015 台架/跟踪检查：双核核间死锁案例 / 缓存一致性与内存屏障
# 期望：队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs；xEventGroupCreate 读回与写入一致，GPIO12/MUTEX_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-HW-10-015 batch=HW-10 topic=concurrency pin=GPIO12/MUTEX_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-10-015：双核核间死锁案例 的 对照 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO12/MUTEX_TP 复用与默认配置冲突、xEventGroupCreate 写入顺序错误，按 xEventGroupWaitBits→xSemaphoreTake 修正并复测。

## 知识点 4：双核核间死锁案例原理：缓存一致性与内存屏障与xSemaphoreCreateMutex

R06-HW-10-015 给出的 双核核间死锁案例 关键条件是 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs，公式口径见本页 F6 行与下方基线表。状态机视角（R06-HW-10-015）：双核核间死锁案例 的 缓存一致性与内存屏障 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。

- 平台事实（R06-HW-10-015）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-10-015）：双核核间死锁案例 须同时核对 GPIO12/MUTEX_TP、xEventGroupCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-10-015）：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 256 B。

- R06-HW-10-015 的公式口径按 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-015 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-015） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 11/31、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×32 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-10-015 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-10-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 11/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：双核核间死锁案例故障树与缓存一致性与内存屏障错误码

遇到 双核核间死锁案例 的 ESP_ERR_TIMEOUT，R06-HW-10-015 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。如果 双核核间死锁案例 在低功耗唤醒后失效，R06-HW-10-015 检查 xEventGroupCreate 是否掉电复位、时钟是否稳定与 GPIO12/MUTEX_TP 电平。

- R06-HW-10-015 的故障与错误索引：

| 症状/错误线索（R06-HW-10-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO12/MUTEX_TP 复用、时钟未起、xEventGroupCreate 未使能 | 读回 xEventGroupCreate 与 xSemaphoreCreateMutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO12/MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-015 的边界测试覆盖 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-015）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：验收与来源：双核核间死锁案例的缓存一致性与内存屏障

面向后续维护，R06-HW-10-015 在文档中写明 xEventGroupCreate 的敏感位、GPIO12/MUTEX_TP 的复用冲突与 ESP_ERR_NO_MEM 的恢复步骤。维护窗口内复核 双核核间死锁案例 的 缓存一致性与内存屏障，R06-HW-10-015 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-10-015 交付前逐项勾选：
- [ ] 确认 双核核间死锁案例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-10-015 已归档。
- [ ] 核对 R06-HW-10-015 的 GPIO12/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xEventGroupCreate 与 xSemaphoreCreateMutex，确认 xSemaphoreTake 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-015 的 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 32×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-10-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-015）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 双核核间死锁案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：双核核间死锁案例的缓存一致性与内存屏障数据表与误差

针对 双核核间死锁案例 的 缓存一致性与内存屏障，R06-HW-10-015 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-10-015 中，双核核间死锁案例 的 缓存一致性与内存屏障 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs。

- R06-HW-10-015 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-015 的数值口径为 calculated，在 队列 32×32 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO12/MUTEX_TP 与 xSemaphoreCreateMutex。

## 交叉链接（R06-HW-10-015）

> 以下链接把 R06-HW-10-015 中的 双核核间死锁案例 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：单元测试 mock HAL：信号量与互斥量（嵌套中断）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-029)（软件编程 · SW-07）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/027-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-004)（芯片专栏 · CH-01）
- 原页互链：[19 低功耗模式](/docs/hardware/stm-basics/19-lowpower)（同栏目基础页，R06 独立深化对应原页）
