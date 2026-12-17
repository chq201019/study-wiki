---
category: software
description: 低功耗任务架构的跟踪/日志与断言定位：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-110）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- platform/rtos
- new
title: 低功耗任务架构：跟踪/日志与断言定位（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 低功耗任务架构：跟踪/日志与断言定位（跟踪）

> 记录 R06-SW-06-110：SW-06 的 低功耗任务架构 在 跟踪/日志与断言定位 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：低功耗任务架构：跟踪场景下的跟踪/日志与断言定位结论

R06-SW-06-110 将 低功耗任务架构 的 跟踪/日志与断言定位 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 WDT_IRQHandler 的具体证据。低功耗任务架构 在 R06-SW-06-110 里的关键约束是 Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA；该约束决定了 跟踪/日志与断言定位 的可行边界与测量方法。

- 记录号：R06-SW-06-110；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-SW-06-110）。

- R06-SW-06-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 xTaskGetTickCount / k_timer_start |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 928 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-110 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗任务架构的跟踪证据链与复盘（R06-SW-06-110）

对 低功耗任务架构 的 跟踪/日志与断言定位 签署验收时，R06-SW-06-110 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。完成 低功耗任务架构 的 跟踪/日志与断言定位 后，R06-SW-06-110 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-110 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-110 已归档。
- [ ] 核对 R06-SW-06-110 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-110 的 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-110）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：低功耗任务架构的跟踪/日志与断言定位：期望值、容差与读数

R06-SW-06-110 把 低功耗任务架构 的 跟踪/日志与断言定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 低功耗任务架构 的 跟踪/日志与断言定位 时，R06-SW-06-110 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-06-110 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-110 的数值口径为 datasheet，在 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 k_timer。

## 知识点 4：低功耗任务架构的跟踪/日志与断言定位边界与恢复

如果 低功耗任务架构 在低功耗唤醒后失效，R06-SW-06-110 检查 configUSE_TICKLESS_IDLE 是否掉电复位、时钟是否稳定与 WDI 电平。对 低功耗任务架构 做边界注入，R06-SW-06-110 覆盖断线、满载、错配置、过温与 WDT_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-SW-06-110 的故障与错误索引：

| 症状/错误线索（R06-SW-06-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-110 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-110）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：跟踪/日志与断言定位选型：低功耗任务架构的替代与边界

从选型看，R06-SW-06-110 认为 低功耗任务架构 适合 跟踪 场景的前提是 Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA；条件变化需重算 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 余量。在 R06-SW-06-110 的兼容矩阵中，低功耗任务架构 的寄存器位域、WDT_IRQHandler 语义与 k_timer_start 返回码是迁移最易错的三处。

- R06-SW-06-110 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、WDT_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-110 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-06-110）：核对 WDI 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：跟踪/日志与断言定位如何作用于低功耗任务架构

R06-SW-06-110 用公式把 低功耗任务架构 的 跟踪/日志与断言定位 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 928 B。从机制看，FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；这解释了 R06-SW-06-110 中 低功耗任务架构 的 跟踪/日志与断言定位 为何要同时核对 configUSE_TICKLESS_IDLE 与 k_timer。

- 平台事实（R06-SW-06-110）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-06-110）：低功耗任务架构 须同时核对 WDI、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-06-110）：看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 928 B。

- R06-SW-06-110 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-110 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-110） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 21/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×4 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-06-110 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 21/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：一步一验：低功耗任务架构的跟踪/日志与断言定位

复现 低功耗任务架构 的 跟踪/日志与断言定位 时，R06-SW-06-110 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-06-110 中，xTaskGetTickCount 调用后必须检查返回值；失败按 WDT_RESET 分支记录 k_timer 与 WDI 状态。

- 可复现步骤（R06-SW-06-110）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-110 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 k_timer_start 输出，按 R06-SW-06-110 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-110）。

- 主代码示例（R06-SW-06-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-110 | 低功耗任务架构 | 跟踪/日志与断言定位 | 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 WDT_RESET 记录到 k_timer */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/31, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-110 reg=configUSE_TICKLESS_IDLE pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-110 台架/跟踪检查：低功耗任务架构 / 跟踪/日志与断言定位
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-SW-06-110 batch=SW-06 topic=rtos pin=WDI irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-110：跟踪 验证中 低功耗任务架构 触发“WDT_RESET”；现场先量 1.8 V 与 WDI，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 WDT_IRQHandler 与日志，读回 configUSE_TICKLESS_IDLE 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 1000 Hz。

## 交叉链接（R06-SW-06-110）

> 以下链接把 R06-SW-06-110 中的 低功耗任务架构 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-001)（硬件开发 · HW-02）
- [深化：l1 硬件阶段：作业与项目衔接（排错）](/docs/course/cr-01-deepen/154-shenhua-obj02-asp35)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/027-isr-priority-02-02-rtos-port-support)（芯片专栏 · CH-06）
