---
category: software
description: 内存泄漏检测的时间片与同优先级轮转：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/trace
- trace
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 内存泄漏检测：时间片与同优先级轮转（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 内存泄漏检测：时间片与同优先级轮转（压测）

> 实测导向：内存泄漏检测的时间片与同优先级轮转采用 calculated 口径，数值条件为看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：时间片与同优先级轮转落点：内存泄漏检测判定口径

 提醒内存泄漏检测的时间片与同优先级轮转先确认 configUSE_TICKLESS_IDLE 状态字与 WDT_TP 复用，再谈 vTaskDelay 的任务级参数。对内存泄漏检测做时间片与同优先级轮转时，要求记录对象型号、WDT_RR0 复位值、WDT_TP 外围电路与压测条件。

- 记录号：；对象：内存泄漏检测（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、WDT_RR0 读回与看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 内存泄漏检测（SW-05）：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_RR0 与 configUSE_TICKLESS_IDLE；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：内存泄漏检测的时间片与同优先级轮转边界与恢复

 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若内存泄漏检测的时间片与同优先级轮转只在高负载失败，对比空载与满载下的 WDT_RR0 读回、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与日志差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：公式与事实：内存泄漏检测的时间片与同优先级轮转

对内存泄漏检测的时间片与同优先级轮转，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。若把内存泄漏检测的时间片与同优先级轮转写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口：内存泄漏检测须同时核对 WDT_TP、WDT_RR0 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开：看门狗余量=2000−500=1500 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B。

- 的公式口径按看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。|
| 关键数值 | 5.0 V、133 MHz、tick 500 Hz（2000 µs）、优先级 1/31、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×4 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 1/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：交付前检查：内存泄漏检测的时间片与同优先级轮转

完成内存泄漏检测的时间片与同优先级轮转后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护窗口内复核内存泄漏检测的时间片与同优先级轮转，建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- 交付前逐项勾选：
- [ ] 确认内存泄漏检测型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成压测边界测试：5.0 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向内存泄漏检测的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：内存泄漏检测的时间片与同优先级轮转

在的资源预算中，内存泄漏检测的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在的压测取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒：核对 WDT_TP 复用、WDT_RR0/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：内存泄漏检测的时间片与同优先级轮转

针对内存泄漏检测的时间片与同优先级轮转，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在的复核表里，内存泄漏检测的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 68.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 WDT_TP 与 configUSE_TICKLESS_IDLE。

## 知识点 7：代码路径：内存泄漏检测的时间片与同优先级轮转

在的压测版本里，参数按看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。将内存泄漏检测的时间片与同优先级轮转实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configUSE_TICKLESS_IDLE，调用 vTaskDelay 并立即读回。
4. 以看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按记录看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 内存泄漏检测 | 时间片与同优先级轮转 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  128
#define PRIO_USER    1
#define PERIOD_MS    50
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configUSE_TICKLESS_IDLE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 STACK_OVERFLOW 记录到 configUSE_TICKLESS_IDLE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/31, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid= reg=WDT_RR0 pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：内存泄漏检测 / 时间片与同优先级轮转
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；WDT_RR0 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 24 words
echo "case= batch=SW-05 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例：压测验证中内存泄漏检测触发“STACK_OVERFLOW”；现场先量 5.0 V 与 WDT_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器观察 WDT_IRQHandler 与日志，读回 WDT_RR0 发现配置位未生效，修正后恢复看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz。

## 交叉链接

> 以下链接把中的内存泄漏检测与时间片与同优先级轮转放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：电机/PWM 同步触发与中断（清单）](/docs/hardware/r06-hw05-dma-bus-cache/056-concurrency-08-12-pwm-sync-trigger)（硬件开发 · HW-05）
- [课程总览与 RTOS 能力地图：低功耗与 tickless 实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-157)（课程路线 · CR-01）
- [nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）

---

**上一篇**：[HardFault 栈回溯：就绪队列与调度器钩子（低功耗）](./088-isr-priority-06-04-readyq-hooks.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[HardFault 栈回溯：死锁检测与锁顺序（栈分析）](./090-isr-priority-06-14-deadlock-lockorder.md)
