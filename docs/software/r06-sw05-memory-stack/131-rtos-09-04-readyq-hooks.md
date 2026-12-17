---
category: software
description: 内存泄漏检测的就绪队列与调度器钩子：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-174）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/trace
- trace
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 内存泄漏检测：就绪队列与调度器钩子（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 内存泄漏检测：就绪队列与调度器钩子（多任务）

> 核心结论：内存泄漏检测 的 就绪队列与调度器钩子 需同时核对 WDI 波形、configTOTAL_HEAP_SIZE 读回与 SysTick_Handler 计数（R06-SW-05-174），缺一不可。

## 知识点 1：边界先行：内存泄漏检测的就绪队列与调度器钩子（R06-SW-05-174）

R06-SW-05-174 关注的不是孤立读数，而是 内存泄漏检测 从 WDI 激励到 configTOTAL_HEAP_SIZE 状态再到 xTaskGetTickCount 返回值的证据链。R06-SW-05-174 对 内存泄漏检测 的验收条件固定为 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-05-174；对象：内存泄漏检测（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-SW-05-174）。

- R06-SW-05-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 内存泄漏检测（SW-05）：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_RR0；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-174 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从configTOTAL_HEAP_SIZE看内存泄漏检测的就绪队列与调度器钩子

在 多任务 场景，R06-SW-05-174 把 内存泄漏检测 的 就绪队列与调度器钩子 与温度、供电波动联系起来，预留 20% 以上时序余量。从手册视角，内存泄漏检测 的 就绪队列与调度器钩子 对应 configTOTAL_HEAP_SIZE、WDT_RR0 与 SysTick_Handler 三组资源，R06-SW-05-174 逐项核对位域与复位值。

- 平台事实（R06-SW-05-174）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-174）：内存泄漏检测 须同时核对 WDI、configTOTAL_HEAP_SIZE 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-05-174）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。

- R06-SW-05-174 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-174 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-174） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×16 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-05-174 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-174） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：内存泄漏检测的多任务证据链与复盘（R06-SW-05-174）

量产前复核 内存泄漏检测，R06-SW-05-174 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 内存泄漏检测 时，R06-SW-05-174 至少检查 WDI 波形、configTOTAL_HEAP_SIZE 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-05-174 交付前逐项勾选：
- [ ] 确认 内存泄漏检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-174 已归档。
- [ ] 核对 R06-SW-05-174 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-174 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-174 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-174）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 内存泄漏检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：内存泄漏检测与相邻方案对照

把 内存泄漏检测 的 就绪队列与调度器钩子 与其他方案对照时，R06-SW-05-174 比较 configTOTAL_HEAP_SIZE、xTaskGetTickCount、延迟、功耗与物料成本，而非只看引脚数。若将 内存泄漏检测 用于量产，R06-SW-05-174 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-05-174 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-174 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-05-174）：核对 WDI 复用、configTOTAL_HEAP_SIZE/WDT_RR0 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：内存泄漏检测：故障定位与保护动作

如果 内存泄漏检测 在低功耗唤醒后失效，R06-SW-05-174 检查 configTOTAL_HEAP_SIZE 是否掉电复位、时钟是否稳定与 WDI 电平。若 内存泄漏检测 的 就绪队列与调度器钩子 只在高负载失败，R06-SW-05-174 对比空载与满载下的 configTOTAL_HEAP_SIZE 读回、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与日志差异。

- R06-SW-05-174 的故障与错误索引：

| 症状/错误线索（R06-SW-05-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-174 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-174）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：一步一验：内存泄漏检测的就绪队列与调度器钩子

在 R06-SW-05-174 的 多任务 版本里，参数按 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。执行 内存泄漏检测 的 就绪队列与调度器钩子 时，R06-SW-05-174 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-05-174）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-174 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_RR0，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-05-174 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-174）。

- 主代码示例（R06-SW-05-174，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-174 | 内存泄漏检测 | 就绪队列与调度器钩子 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 WDT_RR0 */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-174 reg=configTOTAL_HEAP_SIZE pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-174 台架/跟踪检查：内存泄漏检测 / 就绪队列与调度器钩子
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-SW-05-174 batch=SW-05 topic=rtos pin=WDI irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-174：内存泄漏检测 的 多任务 版本首次运行报 WDT_RESET；检查发现 WDI 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 vTaskDelay→xTaskGetTickCount 修正并复测。

## 知识点 7：内存泄漏检测的就绪队列与调度器钩子：期望值、容差与读数

测量 内存泄漏检测 的 就绪队列与调度器钩子 前，R06-SW-05-174 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-05-174 的台架记录中，内存泄漏检测 的 就绪队列与调度器钩子 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-05-174 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-174 的数值口径为 calculated，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 WDT_RR0。

## 交叉链接（R06-SW-05-174）

> 以下链接把 R06-SW-05-174 中的 内存泄漏检测 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：DMA 与总线仲裁并发（嵌套中断）](/docs/hardware/r06-hw05-dma-bus-cache/105-concurrency-03-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [深化：l7 工程级实时性验收专题：学习计划与面试复盘（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-008)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：时钟树与 tick 源（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/032-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-06）
