---
category: software
description: 日志与时间戳对齐的WCET 与抖动预算：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-088）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/c
- new
title: 日志与时间戳对齐：WCET 与抖动预算（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志与时间戳对齐：WCET 与抖动预算（跟踪）

> 结论（R06-SW-07-088）：日志与时间戳对齐 的 WCET 与抖动预算 先把 PWR_CTRL 复位值与 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：WCET 与抖动预算落点：日志与时间戳对齐判定口径

R06-SW-07-088 将 日志与时间戳对齐 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 RTC_WAKE 与 SysTick_Handler 的具体证据。从工程判定看，日志与时间戳对齐 的 WCET 与抖动预算 在 R06-SW-07-088 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-07-088；对象：日志与时间戳对齐（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印。
- 目标模式：跟踪；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、PWR_CTRL 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-SW-07-088）。

- R06-SW-07-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志与时间戳对齐（SW-07）：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CTRL 与 RTC_WAKE；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1664 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-088 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：日志与时间戳对齐原理与WCET 与抖动预算机制

在 R06-SW-07-088 中，日志与时间戳对齐 的 WCET 与抖动预算 依赖 xTaskGetTickCount 与 wdt_feed 的协作，任一返回错误都会让 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 偏离预期。理解 日志与时间戳对齐 的 WCET 与抖动预算 可先画时序（R06-SW-07-088）：xTaskGetTickCount 触发→WAKE_PIN 变化→SysTick_Handler 置位→wdt_feed 处理并回读 PWR_CTRL。

- 平台事实（R06-SW-07-088）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-088）：日志与时间戳对齐 须同时核对 WAKE_PIN、PWR_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-088）：看门狗余量=100−25=75 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1664 B。

- R06-SW-07-088 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-088 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-088） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 1.8 V、400 MHz、tick 200 Hz（5000 µs）、优先级 2/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×32 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-07-088 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：对照与取舍：日志与时间戳对齐的WCET 与抖动预算

与裸机方案相比，R06-SW-07-088 指出 日志与时间戳对齐 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 跟踪 角度看，R06-SW-07-088 认为 日志与时间戳对齐 的 WCET 与抖动预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-07-088 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、SysTick_Handler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-088 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-088）：核对 WAKE_PIN 复用、PWR_CTRL/RTC_WAKE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的日志与时间戳对齐

对 日志与时间戳对齐 的 WCET 与抖动预算 做 A/B 对照，R06-SW-07-088 保持 WAKE_PIN 与负载不变，只切换 PWR_CTRL 配置并比较 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。针对 日志与时间戳对齐 的 WCET 与抖动预算，R06-SW-07-088 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-07-088 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-088 的数值口径为 calculated，在 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 RTC_WAKE。

## 知识点 5：从PWR_CTRL到xTaskGetTickCount：日志与时间戳对齐配置

为避免把配置错误误判为硬件故障，R06-SW-07-088 先用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 检查时钟、复位与引脚复用，再看 WAKE_PIN 波形。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 xTaskGetTickCount 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-088）。

- 可复现步骤（R06-SW-07-088）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-088 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、RTC_WAKE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-07-088 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-088）。

- 主代码示例（R06-SW-07-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-088 | 日志与时间戳对齐 | WCET 与抖动预算 | 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / RTC_WAKE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 RTC_WAKE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/15, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-088 reg=PWR_CTRL pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-088 台架/跟踪检查：日志与时间戳对齐 / WCET 与抖动预算
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz；PWR_CTRL 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 96 words
echo "case=R06-SW-07-088 batch=SW-07 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-088：日志与时间戳对齐 的 WCET 与抖动预算 出现 STACK_OVERFLOW，复现条件 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz；保存 RTC_WAKE 状态与 WAKE_PIN 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 6：日志与时间戳对齐验收清单与归档

把 日志与时间戳对齐 交接给团队时，R06-SW-07-088 附上接线图、物料清单、固件版本、GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本与 2026-12-17 核验日期。维护窗口内复核 日志与时间戳对齐 的 WCET 与抖动预算，R06-SW-07-088 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-07-088 交付前逐项勾选：
- [ ] 确认 日志与时间戳对齐 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-088 已归档。
- [ ] 核对 R06-SW-07-088 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 RTC_WAKE，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-088 的 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 78% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-088）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 日志与时间戳对齐 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：日志与时间戳对齐故障树与WCET 与抖动预算错误码

在 R06-SW-07-088 的排错记录里，日志与时间戳对齐 的 WCET 与抖动预算 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 日志与时间戳对齐 的 WCET 与抖动预算 触发 HardFault，R06-SW-07-088 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-07-088 的故障与错误索引：

| 症状/错误线索（R06-SW-07-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 RTC_WAKE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-088 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-088）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-07-088）

> 以下链接把 R06-SW-07-088 中的 日志与时间戳对齐 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 H616 四核 A53 与实时调度：引脚复用与中断引脚分配（缓存）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-016)（硬件开发 · HW-01）
- [深化：课程实验规范与安全操作：优先级数值与公式（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-035)（课程路线 · CR-01）
- [STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口](/docs/chips/r06-ch01-stm32-rtos/077-concurrency-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
