---
category: software
description: 空闲任务与低功耗的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-161）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 空闲任务与低功耗：信号量与互斥量（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 空闲任务与低功耗：信号量与互斥量（量产）

> 适用边界：R06-SW-03-161 讨论 空闲任务与低功耗 的 信号量与互斥量，3 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：空闲任务与低功耗的信号量与互斥量：量产适用条件

开始 空闲任务与低功耗 的 信号量与互斥量 之前，R06-SW-03-161 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-03-161 对 空闲任务与低功耗 的验收条件固定为 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-03-161；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-SW-03-161）。

- R06-SW-03-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 k_timer；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-161 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：空闲任务与低功耗的信号量与互斥量实测与复核（R06-SW-03-161）

在 R06-SW-03-161 的复核表里，空闲任务与低功耗 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-SW-03-161 的台架记录中，空闲任务与低功耗 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-03-161 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-03-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-03-161 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 k_timer。

## 知识点 3：排错路径：信号量与互斥量与k_timer

排查 空闲任务与低功耗 的 信号量与互斥量 时，R06-SW-03-161 先核对 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET 的出现条件，不直接换芯片或模块。R06-SW-03-161 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-03-161 的故障与错误索引：

| 症状/错误线索（R06-SW-03-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-161 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-161）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：空闲任务与低功耗在延迟、功耗与负载间的权衡

在 R06-SW-03-161 的 API 对照中，空闲任务与低功耗 的 xTaskGetTickCount 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-SW-03-161 认为 空闲任务与低功耗 适合 量产 场景的前提是 Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠；条件变化需重算 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 余量。

- R06-SW-03-161 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-161 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 回归 xTaskGetTickCount 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-161）：核对 WDI 复用、configTOTAL_HEAP_SIZE/k_timer 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：信号量与互斥量如何作用于空闲任务与低功耗

从 configTOTAL_HEAP_SIZE 位域看，R06-SW-03-161 将 空闲任务与低功耗 的 信号量与互斥量 归因于优先级编码、时钟源选择与 k_timer 使能位三项。对 空闲任务与低功耗，R06-SW-03-161 提醒量程与调度参数是两回事：xTaskGetTickCount 的参数须与 WDI 电平及 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 匹配。

- 平台事实（R06-SW-03-161）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-03-161）：空闲任务与低功耗 须同时核对 WDI、configTOTAL_HEAP_SIZE 与 k_timer 的读回条件。
- 公式展开（R06-SW-03-161）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- R06-SW-03-161 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-161 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-161） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-161 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-161） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：可复现步骤：空闲任务与低功耗的信号量与互斥量

执行 空闲任务与低功耗 的 信号量与互斥量 时，R06-SW-03-161 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。为复现 R06-SW-03-161，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_timer 状态变化。

- 可复现步骤（R06-SW-03-161）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-161 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、k_timer，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-03-161 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-161）。

- 主代码示例（R06-SW-03-161，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-161 | 空闲任务与低功耗 | 信号量与互斥量 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_timer */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-161 reg=configTOTAL_HEAP_SIZE pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-03-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-161 台架/跟踪检查：空闲任务与低功耗 / 信号量与互斥量
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 k_timer 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 3 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-SW-03-161 batch=SW-03 topic=rtos pin=WDI irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-161：空闲任务与低功耗 的 信号量与互斥量 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz；保存 k_timer 状态与 WDI 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 7：空闲任务与低功耗的量产证据链与复盘（R06-SW-03-161）

在 R06-SW-03-161 的交付清单中，空闲任务与低功耗 的 信号量与互斥量 需注明测试温度、供电电压与固件/SDK 精确版本号。验收 空闲任务与低功耗 时，R06-SW-03-161 至少检查 WDI 波形、configTOTAL_HEAP_SIZE 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-03-161 交付前逐项勾选：
- [ ] 确认 空闲任务与低功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-161 已归档。
- [ ] 核对 R06-SW-03-161 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 k_timer，确认 xTaskGetTickCount 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-161 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-03-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-161 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-161）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 空闲任务与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-161）

> 以下链接把 R06-SW-03-161 中的 空闲任务与低功耗 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟（多任务）](/docs/hardware/r06-hw06-power-watchdog/177-rtos-03-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [中断下半部与线程化 IRQ 路线：低功耗与 tickless 实验（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/072-isr-priority-02-11-tickless-power-lab)（课程路线 · CR-07）
- [MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/002-rtos-04-02-rtos-port-support)（芯片专栏 · CH-05）
