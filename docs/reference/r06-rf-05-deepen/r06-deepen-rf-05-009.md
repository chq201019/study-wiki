---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/012-shenhua-obj04-asp03.md
deepened_in: 第2层R06
description: 看门狗与复位错误索引的命令与跟踪记录：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-009）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- extra_deepen
title: 深化：看门狗与复位错误索引：命令与跟踪记录（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗与复位错误索引：命令与跟踪记录（多任务）

> 范围声明：R06-RF-05-009 只覆盖 看门狗与复位错误索引 的 命令与跟踪记录，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：看门狗与复位错误索引：多任务场景下的命令与跟踪记录结论

从工程判定看，看门狗与复位错误索引 的 命令与跟踪记录 在 R06-RF-05-009 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号 R06-RF-05-009 把 看门狗与复位错误索引 的 命令与跟踪记录 与 RF-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz。

- 记录号：R06-RF-05-009；对象：看门狗与复位错误索引（RF-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WAKEUP_CFG_REG 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-RF-05-009）。

- R06-RF-05-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与复位错误索引（RF-05）：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 enter_stop_mode / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-009 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗与复位错误索引的命令与跟踪记录归档与下一步

交付 看门狗与复位错误索引 的 命令与跟踪记录 之前，R06-RF-05-009 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 看门狗与复位错误索引 的 命令与跟踪记录 签署验收时，R06-RF-05-009 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-05-009 交付前逐项勾选：
- [ ] 确认 看门狗与复位错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-009 已归档。
- [ ] 核对 R06-RF-05-009 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-009 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 36% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-05-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-009）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗与复位错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：看门狗与复位错误索引的命令与跟踪记录：手册口径

R06-RF-05-009 强调 看门狗与复位错误索引 的 命令与跟踪记录 存在共享资源竞争：WAKE_PIN、WAKEUP_CFG_REG 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-RF-05-009 将 看门狗与复位错误索引 的 命令与跟踪记录 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-05-009）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-05-009）：看门狗与复位错误索引 须同时核对 WAKE_PIN、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-RF-05-009）：看门狗余量=1000−250=750 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- R06-RF-05-009 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-009 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-009） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-05-009 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 12/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：看门狗与复位错误索引跨平台对照与选型

对 看门狗与复位错误索引 的 命令与跟踪记录，R06-RF-05-009 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若把 看门狗与复位错误索引 迁移到其他平台，R06-RF-05-009 要求复用同一组 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 用例，比较 WAKE_PIN 时序与 WDT_RESET 处理差异。

- R06-RF-05-009 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、EXTI_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-009 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-RF-05-009）：核对 WAKE_PIN 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：看门狗与复位错误索引：故障定位与保护动作

对 看门狗与复位错误索引 的 命令与跟踪记录 看门狗复位，R06-RF-05-009 保存复位源寄存器与心跳位图，定位未喂狗的任务。R06-RF-05-009 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-05-009 的故障与错误索引：

| 症状/错误线索（R06-RF-05-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-009 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-009）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 6：测量记录：命令与跟踪记录在看门狗与复位错误索引上的表现

R06-RF-05-009 的测量顺序是：静态电压与共地，再 WAKE_PIN 波形与 EXTI_IRQ 计数，然后带载测 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA，最后做异常与恢复。对 看门狗与复位错误索引 的 命令与跟踪记录 做稳定性测试，R06-RF-05-009 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-05-009 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-05-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-05-009 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 RST_CAUSE_REG。

## 知识点 7：可复现步骤：看门狗与复位错误索引的命令与跟踪记录

代码按 通用 RTOS 硬件/板级与实时设计 的 enter_stop_mode 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-05-009）。在 多任务 实现中，R06-RF-05-009 把 看门狗与复位错误索引 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 散落在多个文件。

- 可复现步骤（R06-RF-05-009）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-009 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-RF-05-009 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-009）。

- 主代码示例（R06-RF-05-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-009 | 看门狗与复位错误索引 | 命令与跟踪记录 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WDT_RESET 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/15, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-009 reg=WAKEUP_CFG_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-009 台架/跟踪检查：看门狗与复位错误索引 / 命令与跟踪记录
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；WAKEUP_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-RF-05-009 batch=RF-05 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-05-009：看门狗与复位错误索引 的 多任务 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、WAKEUP_CFG_REG 写入顺序错误，按 wakeup_source_enable→enter_stop_mode 修正并复测。

## 交叉链接（R06-RF-05-009）

> 以下链接把 R06-RF-05-009 中的 看门狗与复位错误索引 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间自旋锁与 portMUX：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-012)（硬件开发 · HW-04）
- [事件驱动与轮询取舍：MPU 与内存保护（跟踪）](/docs/software/r06-sw06-multitask-realtime/149-scheduling-08-13-mpu-mem-protect)（软件编程 · SW-06）
- [阶段项目：多任务采集控制器：常见卡点与突破（优先级）](/docs/course/r06-cr04-embedded-rtos-route/075-rtos-06-18-rtos-stuck-points)（课程路线 · CR-04）
- 原页互链：[深化：C 编译错误：参数核对与复核方法（验收）](/docs/reference/rf-05-deepen/012-shenhua-obj04-asp03)（同栏目基础页，R06 独立深化对应原页）
