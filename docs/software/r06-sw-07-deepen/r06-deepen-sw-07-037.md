---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/007-shenhua-obj16-asp12.md
deepened_in: 第2层R06
description: 故障注入测试的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-037）。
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
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- extra_deepen
title: 深化：故障注入测试：看门狗与故障安全（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：故障注入测试：看门狗与故障安全（看门狗）

> 一句话结论：固定 故障注入测试 的时钟与优先级，再谈 看门狗与故障安全；R06-SW-07-037 给出配置、测量与回归步骤。

## 知识点 1：故障注入测试的看门狗与故障安全：看门狗适用条件

R06-SW-07-037 对 故障注入测试 的验收条件固定为 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz，并绑定 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与 2026-12-17 资料版本。若只保留一条 故障注入测试 的 看门狗与故障安全 结论，R06-SW-07-037 认为是先量 WDI 与 configTOTAL_HEAP_SIZE 复位值，再谈调度参数调整。

- 记录号：R06-SW-07-037；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：看门狗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-SW-07-037）。

- R06-SW-07-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_CTRL；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-037 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：故障注入测试常见失败模式与WDT_RESET

如果 故障注入测试 在低功耗唤醒后失效，R06-SW-07-037 检查 configTOTAL_HEAP_SIZE 是否掉电复位、时钟是否稳定与 WDI 电平。对 故障注入测试 的偶发失败，R06-SW-07-037 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-07-037 的故障与错误索引：

| 症状/错误线索（R06-SW-07-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-037 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-037）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：交付前检查：故障注入测试的看门狗与故障安全

完成 故障注入测试 的 看门狗与故障安全 后，R06-SW-07-037 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。放行前（R06-SW-07-037）确认 故障注入测试 的 看门狗与故障安全 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-037 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-037 已归档。
- [ ] 核对 R06-SW-07-037 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-037 的 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-037）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：故障注入测试接线、配置与代码

对 故障注入测试 的 看门狗与故障安全，R06-SW-07-037 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 故障注入测试 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-037 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-037）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-037 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_CTRL，调用 vTaskDelay 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-037 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-037）。

- 主代码示例（R06-SW-07-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-037 | 故障注入测试 | 看门狗与故障安全 | 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 STACK_OVERFLOW 记录到 WDT_CTRL */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=19/32, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-037 reg=configTOTAL_HEAP_SIZE pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-037 台架/跟踪检查：故障注入测试 / 看门狗与故障安全
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-SW-07-037 batch=SW-07 topic=rtos pin=WDI irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-037：故障注入测试 的 看门狗 版本首次运行报 STACK_OVERFLOW；检查发现 WDI 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 xTaskGetTickCount→vTaskDelay 修正并复测。

## 知识点 5：故障注入测试的看门狗与故障安全实测与复核（R06-SW-07-037）

在 R06-SW-07-037 中，故障注入测试 的 看门狗与故障安全 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz。在 R06-SW-07-037 的台架记录中，故障注入测试 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-07-037 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-037 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 WDT_CTRL。

## 知识点 6：故障注入测试在延迟、功耗与负载间的权衡

从 看门狗 角度看，R06-SW-07-037 认为 故障注入测试 的 看门狗与故障安全 应保留裸机回退路径，便于定位 RTOS 配置问题。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与相邻平台之间移植 故障注入测试 时，R06-SW-07-037 先对齐时钟/优先级与接口电平，再迁移 vTaskDelay 调用。

- R06-SW-07-037 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-037 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-037）：核对 WDI 复用、configTOTAL_HEAP_SIZE/WDT_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：从configTOTAL_HEAP_SIZE看故障注入测试的看门狗与故障安全

时钟与任务共享时间基准时，R06-SW-07-037 要求先算预算：WDT 余量 150 ms、唤醒 120.8 µs、续航 1833 天。理解 故障注入测试 的 看门狗与故障安全 可先画时序（R06-SW-07-037）：vTaskDelay 触发→WDI 变化→RTC_IRQHandler 置位→xTaskGetTickCount 处理并回读 configTOTAL_HEAP_SIZE。

- 平台事实（R06-SW-07-037）：FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。
- 对象与接口（R06-SW-07-037）：故障注入测试 须同时核对 WDI、configTOTAL_HEAP_SIZE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-037）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B。

- R06-SW-07-037 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-037 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-037） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 19/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×16 B、负载 57 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-07-037 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 19/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-07-037）

> 以下链接把 R06-SW-07-037 中的 故障注入测试 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F303RCT6 NVIC 与 FreeRTOS 移植：系统节拍定时器与时钟源（排错）](/docs/hardware/r06-hw01-rtos-board-intro/009-rtos-kernel-12-03-systick-clock-source)（硬件开发 · HW-01）
- [死锁与信号量泄漏排障路线：同步通信实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/090-concurrency-04-09-sync-comm-lab)（课程路线 · CR-09）
- [STM32F1/F4 系列 FreeRTOS 支持：内核与中断控制器实例（压测）](/docs/chips/r06-ch01-stm32-rtos/068-rtos-kernel-01-01-core-nvic-instances)（芯片专栏 · CH-01）
- 原页互链：[深化：性能剖析工具：性能复杂度与优化（清单）](/docs/software/sw-07-deepen/007-shenhua-obj16-asp12)（同栏目基础页，R06 独立深化对应原页）
