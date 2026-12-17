---
category: software
description: 栈填充诊断实验的跟踪/日志与断言定位：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-145）。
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
- topic/stack
- stack
- topic/trace
- trace
- platform/rtos
- new
title: 栈填充诊断实验：跟踪/日志与断言定位（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈填充诊断实验：跟踪/日志与断言定位（多任务）

> 实测导向（R06-SW-05-145）：栈填充诊断实验 的 跟踪/日志与断言定位 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz，禁止把计算值当实测。

## 知识点 1：跟踪/日志与断言定位落点：栈填充诊断实验判定口径

在 R06-SW-05-145 中，栈填充诊断实验 的 跟踪/日志与断言定位 被量化为 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，并按 calculated 口径分开记录。开始 栈填充诊断实验 的 跟踪/日志与断言定位 之前，R06-SW-05-145 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-05-145；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、WDT_RR0 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-SW-05-145）。

- R06-SW-05-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_RR0 与 configTOTAL_HEAP_SIZE；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-145 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈填充诊断实验验收清单与归档

最后检查 栈填充诊断实验 的跨栏目链接与资料来源，R06-SW-05-145 确认寄存器名、引脚号与版本说明与当前页面一致。对 栈填充诊断实验 的 跟踪/日志与断言定位 签署验收时，R06-SW-05-145 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-05-145 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-145 已归档。
- [ ] 核对 R06-SW-05-145 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configTOTAL_HEAP_SIZE，确认 k_timer_start 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-145 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-05-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-145 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-145）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：跟踪/日志与断言定位实操：栈填充诊断实验接线与初始化

执行 栈填充诊断实验 的 跟踪/日志与断言定位 时，R06-SW-05-145 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_timer_start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-05-145）。

- 可复现步骤（R06-SW-05-145）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-145 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configTOTAL_HEAP_SIZE，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-05-145 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-145）。

- 主代码示例（R06-SW-05-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-145 | 栈填充诊断实验 | 跟踪/日志与断言定位 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configTOTAL_HEAP_SIZE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTOTAL_HEAP_SIZE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-145 reg=WDT_RR0 pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-145 台架/跟踪检查：栈填充诊断实验 / 跟踪/日志与断言定位
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；WDT_RR0 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-SW-05-145 batch=SW-05 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-145：多任务 验证中 栈填充诊断实验 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 1.8 V 与 WAKE_PIN，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 RTC_IRQHandler 与日志，读回 WDT_RR0 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz。

## 知识点 4：机制拆解：跟踪/日志与断言定位如何作用于栈填充诊断实验

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 栈填充诊断实验，R06-SW-05-145 先经 k_timer_start 初始化，再读回 WDT_RR0 确认时钟与优先级设置生效。对 栈填充诊断实验，R06-SW-05-145 提醒量程与调度参数是两回事：k_timer_start 的参数须与 WAKE_PIN 电平及 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 匹配。

- 平台事实（R06-SW-05-145）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-145）：栈填充诊断实验 须同时核对 WAKE_PIN、WDT_RR0 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-05-145）：看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B。

- R06-SW-05-145 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-145 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-145） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 6/31、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×16 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-145 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-145） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：排错路径：跟踪/日志与断言定位与configTOTAL_HEAP_SIZE

R06-SW-05-145 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。遇到 栈填充诊断实验 的 WDT_RESET，R06-SW-05-145 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-05-145 的故障与错误索引：

| 症状/错误线索（R06-SW-05-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-145 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-145）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：栈填充诊断实验在延迟、功耗与负载间的权衡

若把 栈填充诊断实验 迁移到其他平台，R06-SW-05-145 要求复用同一组 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 用例，比较 WAKE_PIN 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。在 R06-SW-05-145 的兼容矩阵中，栈填充诊断实验 的寄存器位域、RTC_IRQHandler 语义与 wdt_feed 返回码是迁移最易错的三处。

- R06-SW-05-145 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-145 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 回归 k_timer_start 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-145）：核对 WAKE_PIN 复用、WDT_RR0/configTOTAL_HEAP_SIZE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：栈填充诊断实验的跟踪/日志与断言定位实测与复核（R06-SW-05-145）

在 R06-SW-05-145 的台架记录中，栈填充诊断实验 的 跟踪/日志与断言定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 栈填充诊断实验 的 跟踪/日志与断言定位 时，R06-SW-05-145 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-05-145 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-145 的数值口径为 calculated，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configTOTAL_HEAP_SIZE。

## 交叉链接（R06-SW-05-145）

> 以下链接把 R06-SW-05-145 中的 栈填充诊断实验 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 中断与 Timer0：复位源与启动时序（清单）](/docs/hardware/r06-hw01-rtos-board-intro/123-isr-priority-09-15-reset-sequence)（硬件开发 · HW-01）
- [深化：l6 系统阶段：核心概念与术语解释](/docs/course/cr-01-deepen/118-shenhua-obj07-asp03)（课程路线 · CR-01）
- [RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/016-scheduling-02-16-debug-trace-support)（芯片专栏 · CH-03）
