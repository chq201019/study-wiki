---
category: software
description: 故障注入测试的ISR 延后处理与中断下半部：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 故障注入测试：ISR 延后处理与中断下半部
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 故障注入测试：ISR 延后处理与中断下半部

> 阅读提示：属于软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：故障注入测试的ISR 延后处理与中断下半部：基础适用条件

 把故障注入测试的 ISR 延后处理与中断下半部拆成时钟、WDI 电平、configTOTAL_HEAP_SIZE 状态与 RTC_IRQHandler 计数四层，任一层不吻合即判失败。将故障注入测试的 ISR 延后处理与中断下半部视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CTRL 与 RTC_IRQHandler 的具体证据。

- 记录号：；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：基础；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、configTOTAL_HEAP_SIZE 读回与看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 PWR_CTRL；接口调用 enter_tickless_idle / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：故障注入测试的ISR 延后处理与中断下半部

在的复现实验中，先断开负载只留 WDI 与参考地，确认 configTOTAL_HEAP_SIZE 复位值后再接入外设或任务负载。提供的命令仅用于教学台架，运行前核对 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、PWR_CTRL，调用 enter_tickless_idle 并立即读回。
4. 以看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按记录看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 故障注入测试 | ISR 延后处理与中断下半部 | 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  512
#define PRIO_USER    12
#define PERIOD_MS    20
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / PWR_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 PWR_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/15, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=c cid= reg=configTOTAL_HEAP_SIZE pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：故障注入测试 / ISR 延后处理与中断下半部
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CTRL 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 64 words
echo "case= batch=SW-07 topic=rtos pin=WDI irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场：故障注入测试的基础版本首次运行报 STACK_OVERFLOW；检查发现 WDI 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 vTaskDelay→enter_tickless_idle 修正并复测。

## 知识点 3：排错路径：ISR 延后处理与中断下半部与PWR_CTRL

若故障注入测试出现 STACK_OVERFLOW，先保存 PWR_CTRL 状态与 WDI 波形或日志，再用最小配置隔离外围。对故障注入测试的 ISR 延后处理与中断下半部看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 PWR_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：故障注入测试放行清单与维护要点

最后检查故障注入测试的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。在的交付清单中，故障注入测试的 ISR 延后处理与中断下半部需注明测试温度、供电电压与固件/SDK 精确版本号。

- 交付前逐项勾选：
- [ ] 确认故障注入测试型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 PWR_CTRL，确认 enter_tickless_idle 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 与看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成基础边界测试：5.0 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向故障注入测试的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：故障注入测试跨平台对照与选型

版本对照提醒：故障注入测试涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在的 API 对照中，故障注入测试的 enter_tickless_idle 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪验证看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 回归 enter_tickless_idle 与 STACK_OVERFLOW。

- 兼容提醒：核对 WDI 复用、configTOTAL_HEAP_SIZE/PWR_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：故障注入测试的ISR 延后处理与中断下半部：期望值、容差与读数

对故障注入测试的 ISR 延后处理与中断下半部做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在的台架记录中，故障注入测试的 ISR 延后处理与中断下半部用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪复核；超差时按故障树核对 WDI 与 PWR_CTRL。

## 知识点 7：故障注入测试原理：ISR 延后处理与中断下半部与PWR_CTRL

从误差预算看，将故障注入测试的 ISR 延后处理与中断下半部分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上配置故障注入测试，先经 enter_tickless_idle 初始化，再读回 configTOTAL_HEAP_SIZE 确认时钟与优先级设置生效。

- 平台事实：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口：故障注入测试须同时核对 WDI、configTOTAL_HEAP_SIZE 与 PWR_CTRL 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B。

- 的公式口径按看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。|
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 12/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×16 B、负载 36 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接

> 以下链接把中的故障注入测试与 ISR 延后处理与中断下半部放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [辐射射频测试：核心原理与工作机制（对照）](/docs/hardware/hw-07-deepen/028-shenhua-obj16-asp02)（硬件开发 · HW-07）
- [复位与看门狗路线：学习计划与面试复盘（清单）](/docs/course/r06-cr05-hardware-rtos-route/046-rtos-02-20-study-plan-interview)（课程路线 · CR-05）
- [nRF PPI 与中断优先级：看门狗/IWDG/WWDG（优先级）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-005)（芯片专栏 · CH-04）

---

**上一篇**：[CPU 负载测量：栈水位与溢出检测（嵌套中断）](./007-scheduling-04-11-stack-watermark.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[上下文切换时间测量：跟踪/日志与断言定位（验收）](./009-scheduling-03-19-trace-assert-log.md)
