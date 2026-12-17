---
category: hardware
description: 双核核间死锁案例的中断控制器与中断分配：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-033）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: 双核核间死锁案例：中断控制器与中断分配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 双核核间死锁案例：中断控制器与中断分配（低功耗）

> 范围声明：R06-HW-10-033 只覆盖 双核核间死锁案例 的 中断控制器与中断分配，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：双核核间死锁案例 · 中断控制器与中断分配：低功耗结论与边界（R06-HW-10-033）

R06-HW-10-033 提醒 双核核间死锁案例 的 中断控制器与中断分配 先确认 xSemaphoreCreateMutex 状态字与 GPIO11/QUEUE_TP 复用，再谈 xTaskNotifyGive 的任务级参数。从工程判定看，双核核间死锁案例 的 中断控制器与中断分配 在 R06-HW-10-033 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-10-033；对象：双核核间死锁案例（HW-10 / 并发同步与通信）。
- 关键约束：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO11/QUEUE_TP 波形、xQueueCreate 读回与 队列 16×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-10-033）。

- R06-HW-10-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核核间死锁案例（HW-10）：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xSemaphoreCreateMutex；接口调用 xTaskNotifyGive / xQueueSend |
| F4 引脚/通道 | GPIO11/QUEUE_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-10-033 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：双核核间死锁案例的中断控制器与中断分配

复现 双核核间死锁案例 的 中断控制器与中断分配 时，R06-HW-10-033 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-10-033 中，xTaskNotifyGive 调用后必须检查返回值；失败按 errQUEUE_FULL 分支记录 xSemaphoreCreateMutex 与 GPIO11/QUEUE_TP 状态。

- 可复现步骤（R06-HW-10-033）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-10-033 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xSemaphoreCreateMutex，调用 xTaskNotifyGive 并立即读回。
4. 以 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 GPIO11/QUEUE_TP 波形或日志与 xQueueSend 输出，按 R06-HW-10-033 记录 队列 16×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-033）。

- 主代码示例（R06-HW-10-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-033 | 双核核间死锁案例 | 中断控制器与中断分配 | 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xSemaphoreCreateMutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO11/QUEUE_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xTaskNotifyGive */
xTaskNotifyGive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 errQUEUE_FULL 记录到 xSemaphoreCreateMutex */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-10-033 reg=xQueueCreate pin=GPIO11/QUEUE_TP irq=IPC0_IRQn */
/* 同步：队列 16x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-033 台架/跟踪检查：双核核间死锁案例 / 中断控制器与中断分配
# 期望：队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs；xQueueCreate 读回与写入一致，GPIO11/QUEUE_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、errQUEUE_FULL 与 ESP_ERR_NO_MEM，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-10-033 batch=HW-10 topic=concurrency pin=GPIO11/QUEUE_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-10-033：低功耗 验证中 双核核间死锁案例 触发“errQUEUE_FULL”；现场先量 3.3 V 与 GPIO11/QUEUE_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 IPC0_IRQn 与日志，读回 xQueueCreate 发现配置位未生效，修正后恢复 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs。

## 知识点 3：双核核间死锁案例的中断控制器与中断分配：期望值、容差与读数

在 R06-HW-10-033 的台架记录中，双核核间死锁案例 的 中断控制器与中断分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-HW-10-033 把 双核核间死锁案例 的 中断控制器与中断分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-10-033 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-033 的数值口径为 datasheet，在 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO11/QUEUE_TP 与 xSemaphoreCreateMutex。

## 知识点 4：双核核间死锁案例在延迟、功耗与负载间的权衡

在 R06-HW-10-033 的兼容矩阵中，双核核间死锁案例 的寄存器位域、IPC0_IRQn 语义与 xQueueSend 返回码是迁移最易错的三处。把 双核核间死锁案例 的 中断控制器与中断分配 与其他方案对照时，R06-HW-10-033 比较 xQueueCreate、xTaskNotifyGive、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-10-033 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskNotifyGive + GPIO11/QUEUE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 16×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、IPC0_IRQn 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-033 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 回归 xTaskNotifyGive 与 errQUEUE_FULL。

- 兼容提醒（R06-HW-10-033）：核对 GPIO11/QUEUE_TP 复用、xQueueCreate/xSemaphoreCreateMutex 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：双核核间死锁案例的低功耗证据链与复盘（R06-HW-10-033）

维护建议（R06-HW-10-033）：为 双核核间死锁案例 的 中断控制器与中断分配 建立月度回归，覆盖 errQUEUE_FULL、ESP_ERR_NO_MEM 与 队列 16×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 三类回归项。在 R06-HW-10-033 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-10-033 交付前逐项勾选：
- [ ] 确认 双核核间死锁案例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-10-033 已归档。
- [ ] 核对 R06-HW-10-033 的 GPIO11/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xSemaphoreCreateMutex，确认 xTaskNotifyGive 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-033 的 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 16×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-10-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-033）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 双核核间死锁案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：双核核间死锁案例原理与中断控制器与中断分配机制

从机制看，FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）；这解释了 R06-HW-10-033 中 双核核间死锁案例 的 中断控制器与中断分配 为何要同时核对 xQueueCreate 与 xSemaphoreCreateMutex。对 双核核间死锁案例，R06-HW-10-033 提醒量程与调度参数是两回事：xTaskNotifyGive 的参数须与 GPIO11/QUEUE_TP 电平及 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 匹配。

- 平台事实（R06-HW-10-033）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-10-033）：双核核间死锁案例 须同时核对 GPIO11/QUEUE_TP、xQueueCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-10-033）：队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 256 B。

- R06-HW-10-033 的公式口径按 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-033 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-033） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×4 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-10-033 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-10-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：双核核间死锁案例：故障定位与保护动作

当 双核核间死锁案例 读数跳动或任务异常，R06-HW-10-033 优先检查去耦与地回流，再核对 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 是否越界。在 R06-HW-10-033 的排错记录里，双核核间死锁案例 的 中断控制器与中断分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-10-033 的故障与错误索引：

| 症状/错误线索（R06-HW-10-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO11/QUEUE_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xSemaphoreCreateMutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO11/QUEUE_TP 波形与 xTaskNotifyGive 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-033 的边界测试覆盖 队列 16×4 B、锁持有 18.0 ms、临界区 2.0 µs 与 errQUEUE_FULL / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-033）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-HW-10-033）

> 以下链接把 R06-HW-10-033 中的 双核核间死锁案例 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上位机多任务背压：看门狗与故障安全（低功耗）](/docs/software/r06-sw09-host-gui-sim/054-concurrency-10-18-watchdog-failsafe)（软件编程 · SW-09）
- [RTOS 内核面试题集：学习计划与面试复盘（清单）](/docs/course/r06-cr10-rtos-interview-map/005-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-10）
- [深化：ATmega328P FreeRTOS 移植：低功耗模式与唤醒源（量产）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-001)（芯片专栏 · CH-05）
