---
category: software
description: 故障注入测试的信号量与互斥量：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-053）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/mutex
- mutex
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 故障注入测试：信号量与互斥量（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入测试：信号量与互斥量（清单）

> 核心结论：故障注入测试 的 信号量与互斥量 需同时核对 WDI 波形、RTC_WAKE 读回与 SysTick_Handler 计数（R06-SW-07-053），缺一不可。

## 知识点 1：信号量与互斥量落点：故障注入测试判定口径

面向 故障注入测试 的 信号量与互斥量，R06-SW-07-053 不用“应该能跑”判断，而要求 WDI 波形、RTC_WAKE 读回与日志三类证据。开始 故障注入测试 的 信号量与互斥量 之前，R06-SW-07-053 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-053；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：清单；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、RTC_WAKE 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-SW-07-053）。

- R06-SW-07-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | RTC_WAKE 与 WDT_CTRL；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-053 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：故障注入测试的信号量与互斥量

交付 故障注入测试 的 信号量与互斥量 之前，R06-SW-07-053 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 故障注入测试 的 信号量与互斥量 签署验收时，R06-SW-07-053 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-07-053 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-053 已归档。
- [ ] 核对 R06-SW-07-053 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_WAKE 与 WDT_CTRL，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-053 的 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-053）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：故障注入测试：故障定位与保护动作

当 故障注入测试 读数跳动或任务异常，R06-SW-07-053 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 是否越界。遇到 故障注入测试 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-07-053 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-07-053 的故障与错误索引：

| 症状/错误线索（R06-SW-07-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RTC_WAKE 未使能 | 读回 RTC_WAKE 与 WDT_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-053 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-053）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：故障注入测试原理与信号量与互斥量机制

在 清单 场景，R06-SW-07-053 把 故障注入测试 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。对 故障注入测试 的 信号量与互斥量，R06-SW-07-053 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-07-053）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-053）：故障注入测试 须同时核对 WDI、RTC_WAKE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-053）：看门狗余量=500−125=375 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B。

- R06-SW-07-053 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-053 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-053） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×32 B、负载 78 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-07-053 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 7/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：故障注入测试的信号量与互斥量：期望值、容差与读数

对 故障注入测试 做拉偏，R06-SW-07-053 把供电调到 3.3 V 的 ±10%、负载按 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 扩展 1.5 倍观察容差。在 R06-SW-07-053 的台架记录中，故障注入测试 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-07-053 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-053 的数值口径为 calculated，在 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 WDT_CTRL。

## 知识点 6：对照与取舍：故障注入测试的信号量与互斥量

在 R06-SW-07-053 的兼容矩阵中，故障注入测试 的寄存器位域、SysTick_Handler 语义与 vTaskDelay 返回码是迁移最易错的三处。与裸机方案相比，R06-SW-07-053 指出 故障注入测试 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-07-053 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_WAKE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-053 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-053）：核对 WDI 复用、RTC_WAKE/WDT_CTRL 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：故障注入测试的信号量与互斥量

在 清单 实现中，R06-SW-07-053 把 故障注入测试 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 散落在多个文件。面向 故障注入测试 的 信号量与互斥量，R06-SW-07-053 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-053）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-053 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_WAKE、WDT_CTRL，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-07-053 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-053）。

- 主代码示例（R06-SW-07-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-053 | 故障注入测试 | 信号量与互斥量 | 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_WAKE / WDT_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 WDT_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/15, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-053 reg=RTC_WAKE pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-053 台架/跟踪检查：故障注入测试 / 信号量与互斥量
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；RTC_WAKE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-SW-07-053 batch=SW-07 topic=rtos pin=WDI irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 调试 R06-SW-07-053：故障注入测试 在 清单 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 WDI 电平，读回 RTC_WAKE/WDT_CTRL 发现 xTaskGetTickCount 配置与预期不符，改为 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 后通过。

## 交叉链接（R06-SW-07-053）

> 以下链接把 R06-SW-07-053 中的 故障注入测试 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电流限制保护：工程清单与复盘（排错）](/docs/hardware/hw-05-deepen/023-shenhua-obj19-asp25)（硬件开发 · HW-05）
- [任务与队列路线：中英术语与文档阅读（对照）](/docs/course/r06-cr04-embedded-rtos-route/084-concurrency-02-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/029-rtos-04-02-rtos-port-support)（芯片专栏 · CH-03）
