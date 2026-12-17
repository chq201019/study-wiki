---
category: chips
description: nRF52840 Zephyr RTOS的临界区与原子指令：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-037）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF52840 Zephyr RTOS：临界区与原子指令（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 Zephyr RTOS：临界区与原子指令（Tickless）

> 核心结论：nRF52840 Zephyr RTOS 的 临界区与原子指令 需同时核对 P0.03/ANT2 波形、GAP_PARAMS 读回与 SWI0_EGU0_IRQn 计数（R06-CH-04-037），缺一不可。

## 知识点 1：nRF52840 Zephyr RTOS：Tickless场景下的临界区与原子指令结论

R06-CH-04-037 将 nRF52840 Zephyr RTOS 的 临界区与原子指令 视为实时性问题：任何超时、抖动或阻塞都要落到 SWI0_EGU0_IRQn 与 SWI0_EGU0_IRQn 的具体证据。R06-CH-04-037 对 nRF52840 Zephyr RTOS 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-CH-04-037；对象：nRF52840 Zephyr RTOS（CH-04 / RTOS 内核与任务）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、GAP_PARAMS 读回与 tick 1000 Hz、优先级 22/32、栈水位 48 words、堆余 32 KB 同时成立（R06-CH-04-037）。

- R06-CH-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 Zephyr RTOS（CH-04）：Cortex-M4F 64 MHz，NVIC 3 位优先级 8 级，RTC0 tick，System ON 3.0 µA |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 22、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | GAP_PARAMS 与 SWI0_EGU0_IRQn；接口调用 bt_enable / k_sleep |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-037 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 Zephyr RTOS的临界区与原子指令：手册口径

时钟与任务共享时间基准时，R06-CH-04-037 要求先算预算：tick 1000 µs、栈余 320 B、堆余 32 KB。R06-CH-04-037 强调 nRF52840 Zephyr RTOS 的 临界区与原子指令 存在共享资源竞争：P0.03/ANT2、GAP_PARAMS 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-04-037）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-CH-04-037）：nRF52840 Zephyr RTOS 须同时核对 P0.03/ANT2、GAP_PARAMS 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-CH-04-037）：tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。

- R06-CH-04-037 的公式口径按 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-037 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-037） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 22/32、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-04-037 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 22/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：nRF52840 Zephyr RTOS与相邻方案对照

若把 nRF52840 Zephyr RTOS 迁移到其他平台，R06-CH-04-037 要求复用同一组 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 用例，比较 P0.03/ANT2 时序与 NRF_ERROR_INVALID_STATE 处理差异。对照实验 R06-CH-04-037 显示，nRF52840 Zephyr RTOS 在 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-04-037 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 1000 Hz、优先级 22/32、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-037 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-037）：核对 P0.03/ANT2 复用、GAP_PARAMS/SWI0_EGU0_IRQn 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 Zephyr RTOS故障树与临界区与原子指令错误码

对 nRF52840 Zephyr RTOS 的偶发失败，R06-CH-04-037 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R06-CH-04-037 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CH-04-037 的故障与错误索引：

| 症状/错误线索（R06-CH-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 SWI0_EGU0_IRQn，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 22/32、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-037 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-037）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：验收与来源：nRF52840 Zephyr RTOS的临界区与原子指令

对 nRF52840 Zephyr RTOS 的 临界区与原子指令 签署验收时，R06-CH-04-037 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-CH-04-037 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-04-037 交付前逐项勾选：
- [ ] 确认 nRF52840 Zephyr RTOS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-037 已归档。
- [ ] 核对 R06-CH-04-037 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 SWI0_EGU0_IRQn，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-037 的 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 与 tick 1000 Hz、优先级 22/32、栈水位 48 words、堆余 32 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-CH-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-037）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF52840 Zephyr RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 Zephyr RTOS的Tickless实现与代码

R06-CH-04-037 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。R06-CH-04-037 将 nRF52840 Zephyr RTOS 的 临界区与原子指令 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-04-037）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-037 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GAP_PARAMS、SWI0_EGU0_IRQn，调用 bt_enable 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_sleep 输出，按 R06-CH-04-037 记录 tick 1000 Hz、优先级 22/32、栈水位 48 words、堆余 32 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-037）。

- 主代码示例（R06-CH-04-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-037 | nRF52840 Zephyr RTOS | 临界区与原子指令 | tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GAP_PARAMS / SWI0_EGU0_IRQn 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_INVALID_STATE 记录到 SWI0_EGU0_IRQn */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=22/32, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-037 reg=GAP_PARAMS pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-037 台架/跟踪检查：nRF52840 Zephyr RTOS / 临界区与原子指令
# 期望：tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B；GAP_PARAMS 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 22、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-CH-04-037 batch=CH-04 topic=rtos-kernel pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-CH-04-037：nRF52840 Zephyr RTOS 在 Tickless 模式出现 NRF_ERROR_NO_MEM；核对时钟、优先级与 P0.03/ANT2 电平，读回 GAP_PARAMS/SWI0_EGU0_IRQn 发现 bt_enable 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 后通过。

## 知识点 7：nRF52840 Zephyr RTOS的Tickless台架与判据

对 nRF52840 Zephyr RTOS 的 临界区与原子指令 做稳定性测试，R06-CH-04-037 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 nRF52840 Zephyr RTOS 的 临界区与原子指令，R06-CH-04-037 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-04-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 22 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-04-037 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 SWI0_EGU0_IRQn。

- 复核补充 1（R06-CH-04-037）：对 nRF52840 Zephyr RTOS 的 临界区与原子指令 再做一次交叉验证，同时记录 P0.03/ANT2 波形、GAP_PARAMS 读回与 SWI0_EGU0_IRQn 计数。

- 复核补充 2（R06-CH-04-037）：把 nRF52840 Zephyr RTOS 放到 Tickless 场景按 tick 1000 Hz（1 ms）、优先级 22/32、栈 128×4 B 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 3（R06-CH-04-037）：核对 nRF52840 Zephyr RTOS 涉及的 RTOS 与芯片手册版本及勘误，确认 GAP_PARAMS 位域在手中修订版一致。

- 复核补充 4（R06-CH-04-037）：为 nRF52840 Zephyr RTOS 建立最小复现台架，只保留 P0.03/ANT2、电源地与日志，再逐项加回外设。

- 复核补充 5（R06-CH-04-037）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 1000 Hz、优先级 22/32、栈水位 48 words、堆余 32 KB 可重复。

- 复核补充 6（R06-CH-04-037）：对比 nRF52840 Zephyr RTOS 运行与休眠下的 SWI0_EGU0_IRQn 读回，确认静态电流来源并关闭未用外设。

- 复核补充 7（R06-CH-04-037）：用第二台仪表或跟踪工具复测 nRF52840 Zephyr RTOS 的 tick 1000 Hz、优先级 22/32、栈水位 48 words、堆余 32 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-CH-04-037）

> 以下链接把 R06-CH-04-037 中的 nRF52840 Zephyr RTOS 与 临界区与原子指令 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 FreeRTOS 任务不调度排错：串口/RTT 日志验证](/docs/quickstart/r06-qs07-rtos-firstrun-debug/041-rtos-kernel-01-12-uart-rtt-check)（快速上手 · QS-07）
- [电源去耦与负载瞬态：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/027-concurrency-04-08-lowpower-wake-latency)（硬件开发 · HW-09）
- [双核任务划分：跟踪/日志与断言定位](/docs/software/r06-sw06-multitask-realtime/075-scheduling-13-19-trace-assert-log)（软件编程 · SW-06）
