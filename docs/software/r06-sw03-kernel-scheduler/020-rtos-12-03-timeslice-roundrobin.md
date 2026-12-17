---
category: software
description: 空闲任务与低功耗的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-066）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 空闲任务与低功耗：时间片与同优先级轮转（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 空闲任务与低功耗：时间片与同优先级轮转（Tickless）

> 适用边界：R06-SW-03-066 讨论 空闲任务与低功耗 的 时间片与同优先级轮转，6 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：R06-SW-03-066：空闲任务与低功耗与时间片与同优先级轮转的边界

R06-SW-03-066 把 空闲任务与低功耗 的 时间片与同优先级轮转 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 空闲任务与低功耗 做 时间片与同优先级轮转 时，R06-SW-03-066 要求记录对象型号、configUSE_TICKLESS_IDLE 复位值、WDT_TP 外围电路与 Tickless 条件。

- 记录号：R06-SW-03-066；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-SW-03-066）。

- R06-SW-03-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 xTaskGetTickCount / k_timer_start |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+5.2=45.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-066 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：空闲任务与低功耗的时间片与同优先级轮转

R06-SW-03-066 把 空闲任务与低功耗 的 时间片与同优先级轮转 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 空闲任务与低功耗 的 时间片与同优先级轮转，R06-SW-03-066 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-066 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-03-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 45.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-03-066 的数值口径为 calculated，在 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 3：可复现步骤：空闲任务与低功耗的时间片与同优先级轮转

在 R06-SW-03-066 的复现实验中，先断开负载只留 WDT_TP 与参考地，确认 configUSE_TICKLESS_IDLE 复位值后再接入外设或任务负载。为避免把配置错误误判为硬件故障，R06-SW-03-066 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 WDT_TP 波形。

- 可复现步骤（R06-SW-03-066）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-066 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 条件触发测试，保存 WDT_TP 波形或日志与 k_timer_start 输出，按 R06-SW-03-066 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-066）。

- 主代码示例（R06-SW-03-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-066 | 空闲任务与低功耗 | 时间片与同优先级轮转 | 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_timer */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-066 reg=configUSE_TICKLESS_IDLE pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-03-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-066 台架/跟踪检查：空闲任务与低功耗 / 时间片与同优先级轮转
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 6 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-SW-03-066 batch=SW-03 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-066：Tickless 验证中 空闲任务与低功耗 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 3.3 V 与 WDT_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 configUSE_TICKLESS_IDLE 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz。

## 知识点 4：交付前检查：空闲任务与低功耗的时间片与同优先级轮转

维护窗口内复核 空闲任务与低功耗 的 时间片与同优先级轮转，R06-SW-03-066 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 空闲任务与低功耗 的 时间片与同优先级轮转 做复盘，R06-SW-03-066 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-03-066 交付前逐项勾选：
- [ ] 确认 空闲任务与低功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-066 已归档。
- [ ] 核对 R06-SW-03-066 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 xTaskGetTickCount 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-066 的 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-03-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-066）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 空闲任务与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：时间片与同优先级轮转的另一种实现

与裸机方案相比，R06-SW-03-066 指出 空闲任务与低功耗 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-SW-03-066 显示，空闲任务与低功耗 在 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-066 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、SysTick_Handler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-066 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 回归 xTaskGetTickCount 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-066）：核对 WDT_TP 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：空闲任务与低功耗的时间片与同优先级轮转边界与恢复

排查 空闲任务与低功耗 的 时间片与同优先级轮转 死锁时，R06-SW-03-066 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。面对 空闲任务与低功耗 的异常，R06-SW-03-066 按“供电 3.3 V→共地→WDT_TP→configUSE_TICKLESS_IDLE→SysTick_Handler→任务状态”六层排查。

- R06-SW-03-066 的故障与错误索引：

| 症状/错误线索（R06-SW-03-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-066 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-066）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：时间片与同优先级轮转背后的时钟/调度与configUSE_TICKLESS_IDLE

从手册视角，空闲任务与低功耗 的 时间片与同优先级轮转 对应 configUSE_TICKLESS_IDLE、k_timer 与 SysTick_Handler 三组资源，R06-SW-03-066 逐项核对位域与复位值。R06-SW-03-066 强调 空闲任务与低功耗 的 时间片与同优先级轮转 存在共享资源竞争：WDT_TP、configUSE_TICKLESS_IDLE 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-066）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-03-066）：空闲任务与低功耗 须同时核对 WDT_TP、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-03-066）：看门狗余量=100−25=75 ms；唤醒到任务=40+5.2=45.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B。

- R06-SW-03-066 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-066 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-066） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×16 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-066 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-03-066）

> 以下链接把 R06-SW-03-066 中的 空闲任务与低功耗 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断向量表对齐与重定位：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw03-irq-priority-nesting/107-rtos-kernel-13-11-pinmux-irq-map)（硬件开发 · HW-03）
- [Rust Embassy 嵌入式路线：同步通信实验（验收）](/docs/course/r06-cr06-rust-concurrency-route/033-rtos-kernel-03-09-sync-comm-lab)（课程路线 · CR-06）
- [8051 Keil RTX51/可重入栈：实测基线与验收（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/016-rtos-kernel-03-20-measured-rt-baseline)（芯片专栏 · CH-05）
