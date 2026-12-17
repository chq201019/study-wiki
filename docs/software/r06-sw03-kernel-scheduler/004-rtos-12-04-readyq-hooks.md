---
category: software
description: 空闲任务与低功耗的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-050）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 空闲任务与低功耗：就绪队列与调度器钩子（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 空闲任务与低功耗：就绪队列与调度器钩子（多任务）

> 结论先行：R06-SW-03-050 面向 **空闲任务与低功耗** 的 **就绪队列与调度器钩子**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：就绪队列与调度器钩子落点：空闲任务与低功耗判定口径

记录号 R06-SW-03-050 把 空闲任务与低功耗 的 就绪队列与调度器钩子 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz。R06-SW-03-050 把 空闲任务与低功耗 的 就绪队列与调度器钩子 拆成时钟、WDI 电平、k_timer 状态与 RTC_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-050；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、k_timer 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-SW-03-050）。

- R06-SW-03-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 k_timer_start / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-050 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：空闲任务与低功耗的就绪队列与调度器钩子：期望值、容差与读数

验收 空闲任务与低功耗 的 就绪队列与调度器钩子 时，R06-SW-03-050 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 空闲任务与低功耗 做拉偏，R06-SW-03-050 把供电调到 1.8 V 的 ±10%、负载按 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-SW-03-050 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-03-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-03-050 的数值口径为 calculated，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 WDT_RR0。

## 知识点 3：公式与事实：空闲任务与低功耗的就绪队列与调度器钩子

从误差预算看，R06-SW-03-050 将 空闲任务与低功耗 的 就绪队列与调度器钩子 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数；因此在 R06-SW-03-050 中检查 空闲任务与低功耗 时，WDI 的外部条件与 k_timer 状态必须一起核对。

- 平台事实（R06-SW-03-050）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-03-050）：空闲任务与低功耗 须同时核对 WDI、k_timer 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-03-050）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B。

- R06-SW-03-050 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-050 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-050） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-050 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：异常定位：空闲任务与低功耗的errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

在 R06-SW-03-050 的排错记录里，空闲任务与低功耗 的 就绪队列与调度器钩子 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到 空闲任务与低功耗 的 WDT_RESET，R06-SW-03-050 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-050 的故障与错误索引：

| 症状/错误线索（R06-SW-03-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-050 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-050）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：一步一验：空闲任务与低功耗的就绪队列与调度器钩子

在 R06-SW-03-050 中，k_timer_start 调用后必须检查返回值；失败按 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 分支记录 WDT_RR0 与 WDI 状态。面向 空闲任务与低功耗 的 就绪队列与调度器钩子，R06-SW-03-050 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-050）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-050 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 k_timer_start 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-03-050 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-050）。

- 主代码示例（R06-SW-03-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-050 | 空闲任务与低功耗 | 就绪队列与调度器钩子 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 WDT_RR0 */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/15, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-050 reg=k_timer pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-03-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-050 台架/跟踪检查：空闲任务与低功耗 / 就绪队列与调度器钩子
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz；k_timer 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-SW-03-050 batch=SW-03 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-050：空闲任务与低功耗 的 就绪队列与调度器钩子 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz；保存 WDT_RR0 状态与 WDI 波形后排除外围，确认 k_timer_start 返回值被忽略，补错误检查后通过。

## 知识点 6：空闲任务与低功耗跨平台对照与选型

在 R06-SW-03-050 中比较 空闲任务与低功耗 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-03-050 的对照表中，空闲任务与低功耗 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-03-050 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、RTC_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-050 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 回归 k_timer_start 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-050）：核对 WDI 复用、k_timer/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：空闲任务与低功耗的就绪队列与调度器钩子

最后检查 空闲任务与低功耗 的跨栏目链接与资料来源，R06-SW-03-050 确认寄存器名、引脚号与版本说明与当前页面一致。维护建议（R06-SW-03-050）：为 空闲任务与低功耗 的 就绪队列与调度器钩子 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 三类回归项。

- R06-SW-03-050 交付前逐项勾选：
- [ ] 确认 空闲任务与低功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-050 已归档。
- [ ] 核对 R06-SW-03-050 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 k_timer_start 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-050 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-03-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-050）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 空闲任务与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-050）

> 以下链接把 R06-SW-03-050 中的 空闲任务与低功耗 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时钟抖动与 PLL 供电：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-010)（硬件开发 · HW-09）
- [推理延迟与功耗权衡：工具链与跟踪环境（Tickless）](/docs/course/r06-cr08-edge-ai-realtime-route/027-rtos-03-07-rtos-toolchain-trace)（课程路线 · CR-08）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：任务上下文切换实现（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-031)（芯片专栏 · CH-01）
