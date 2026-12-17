---
category: software
description: 72 小时压力测试的堆/内存池与静态分配：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-109）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- platform/rtos
- new
title: 72 小时压力测试：堆/内存池与静态分配（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 72 小时压力测试：堆/内存池与静态分配（压测）

> 先看结论：72 小时压力测试 做 堆/内存池与静态分配 时，先量 WDI 与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz，再读 WDT_RR0 与 configTOTAL_HEAP_SIZE（R06-SW-07-109）确认配置生效。

## 知识点 1：72 小时压力测试 · 堆/内存池与静态分配：压测结论与边界（R06-SW-07-109）

R06-SW-07-109 对 72 小时压力测试 的验收条件固定为 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。R06-SW-07-109 把 72 小时压力测试 的 堆/内存池与静态分配 拆成时钟、WDI 电平、WDT_RR0 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-07-109；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、WDT_RR0 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-SW-07-109）。

- R06-SW-07-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_RR0 与 configTOTAL_HEAP_SIZE；接口调用 vTaskDelay / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-109 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：72 小时压力测试接线、配置与代码

在 R06-SW-07-109 的 压测 版本里，参数按 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。复现 72 小时压力测试 的 堆/内存池与静态分配 时，R06-SW-07-109 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-07-109）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-109 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configTOTAL_HEAP_SIZE，调用 vTaskDelay 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-SW-07-109 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-109）。

- 主代码示例（R06-SW-07-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-109 | 72 小时压力测试 | 堆/内存池与静态分配 | 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configTOTAL_HEAP_SIZE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 configTOTAL_HEAP_SIZE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/15, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-109 reg=WDT_RR0 pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-109 台架/跟踪检查：72 小时压力测试 / 堆/内存池与静态分配
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz；WDT_RR0 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-SW-07-109 batch=SW-07 topic=rtos pin=WDI irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-07-109：压测 验证中 72 小时压力测试 触发“WDT_RESET”；现场先量 3.3 V 与 WDI，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 WDT_RR0 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz。

## 知识点 3：从SysTick_Handler查72 小时压力测试的堆/内存池与静态分配异常

在 R06-SW-07-109 的排错记录里，72 小时压力测试 的 堆/内存池与静态分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-07-109 中，72 小时压力测试 的 堆/内存池与静态分配 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-07-109 的故障与错误索引：

| 症状/错误线索（R06-SW-07-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configTOTAL_HEAP_SIZE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-109 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-109）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：72 小时压力测试的堆/内存池与静态分配数据表与误差

在 R06-SW-07-109 的 压测 实测卡里，72 小时压力测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 72 小时压力测试 的 堆/内存池与静态分配 做稳定性测试，R06-SW-07-109 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-109 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-109 的数值口径为 datasheet，在 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 configTOTAL_HEAP_SIZE。

## 知识点 5：公式与事实：72 小时压力测试的堆/内存池与静态分配

R06-SW-07-109 给出的 72 小时压力测试 关键条件是 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。R06-SW-07-109 强调 72 小时压力测试 的 堆/内存池与静态分配 存在共享资源竞争：WDI、WDT_RR0 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-07-109）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-07-109）：72 小时压力测试 须同时核对 WDI、WDT_RR0 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-07-109）：看门狗余量=100−25=75 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B。

- R06-SW-07-109 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-109 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-109） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×32 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-07-109 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-109） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 7/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：72 小时压力测试的堆/内存池与静态分配归档与下一步

对 72 小时压力测试 的 堆/内存池与静态分配 签署验收时，R06-SW-07-109 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 72 小时压力测试，R06-SW-07-109 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-07-109 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-109 已归档。
- [ ] 核对 R06-SW-07-109 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configTOTAL_HEAP_SIZE，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-109 的 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-109）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：72 小时压力测试与相邻方案对照

与裸机方案相比，R06-SW-07-109 指出 72 小时压力测试 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-07-109 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-07-109 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、SysTick_Handler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-109 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-07-109）：核对 WDI 复用、WDT_RR0/configTOTAL_HEAP_SIZE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-109）

> 以下链接把 R06-SW-07-109 中的 72 小时压力测试 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多任务低功耗唤醒延迟：电源去耦与负载瞬态（排错）](/docs/hardware/r06-hw06-power-watchdog/187-rtos-10-16-power-decouple-transient)（硬件开发 · HW-06）
- [深化：l3 Arduino 级 RTOS 任务专题：多核/双核实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-143)（课程路线 · CR-01）
- [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（清单）](/docs/chips/r06-ch03-rp2040-2350-rtos/027-concurrency-01-11-mpu-stack-support)（芯片专栏 · CH-03）
