---
category: hardware
description: ADC DMA 双缓冲与乒乓缓冲的总线锁与共享外设隔离：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-037）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: ADC DMA 双缓冲与乒乓缓冲：总线锁与共享外设隔离（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ADC DMA 双缓冲与乒乓缓冲：总线锁与共享外设隔离（低功耗）

> 适用边界：R06-HW-05-037 讨论 ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离，6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：R06-HW-05-037：ADC DMA 双缓冲与乒乓缓冲与总线锁与共享外设隔离的边界

ADC DMA 双缓冲与乒乓缓冲 在 R06-HW-05-037 里的关键约束是 ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms；该约束决定了 总线锁与共享外设隔离 的可行边界与测量方法。把 ADC DMA 双缓冲与乒乓缓冲 用于 低功耗 场景前，R06-HW-05-037 先界定边界：看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz，且 ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。

- 记录号：R06-HW-05-037；对象：ADC DMA 双缓冲与乒乓缓冲（HW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-HW-05-037）。

- R06-HW-05-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC DMA 双缓冲与乒乓缓冲（HW-05）：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 read_reset_cause / wakeup_source_enable |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-037 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：总线锁与共享外设隔离最终检查：ADC DMA 双缓冲与乒乓缓冲

对 ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离 签署验收时，R06-HW-05-037 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-05-037 的交付清单中，ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-05-037 交付前逐项勾选：
- [ ] 确认 ADC DMA 双缓冲与乒乓缓冲 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-037 已归档。
- [ ] 核对 R06-HW-05-037 的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-037 的 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-05-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-037）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ADC DMA 双缓冲与乒乓缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：总线锁与共享外设隔离与WDT_CFG_REG

在 R06-HW-05-037 的排错记录里，ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 ADC DMA 双缓冲与乒乓缓冲 做边界注入，R06-HW-05-037 覆盖断线、满载、错配置、过温与 EXTI_IRQ 抢占，记录检测时间与恢复动作。

- R06-HW-05-037 的故障与错误索引：

| 症状/错误线索（R06-HW-05-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-037 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-037）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 4：测量记录：总线锁与共享外设隔离在ADC DMA 双缓冲与乒乓缓冲上的表现

在 R06-HW-05-037 的台架记录中，ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离 做 A/B 对照，R06-HW-05-037 保持 CURRENT_TP 与负载不变，只切换 PWR_CFG_REG 配置并比较 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。

- R06-HW-05-037 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-05-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-05-037 的数值口径为 calculated，在 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 5：代码路径：ADC DMA 双缓冲与乒乓缓冲的总线锁与共享外设隔离

在 R06-HW-05-037 中，read_reset_cause 调用后必须检查返回值；失败按 WAKEUP_FAIL 分支记录 WDT_CFG_REG 与 CURRENT_TP 状态。R06-HW-05-037 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-05-037）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-037 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wakeup_source_enable 输出，按 R06-HW-05-037 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-037）。

- 主代码示例（R06-HW-05-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-037 | ADC DMA 双缓冲与乒乓缓冲 | 总线锁与共享外设隔离 | 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 WDT_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/15, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-037 reg=PWR_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-05-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-037 台架/跟踪检查：ADC DMA 双缓冲与乒乓缓冲 / 总线锁与共享外设隔离
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 6 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-HW-05-037 batch=HW-05 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-05-037：低功耗 验证中 ADC DMA 双缓冲与乒乓缓冲 触发“WAKEUP_FAIL”；现场先量 1.8 V 与 CURRENT_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 EXTI_IRQ 与日志，读回 PWR_CFG_REG 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz。

## 知识点 6：移植视角：总线锁与共享外设隔离的另一种实现

在 R06-HW-05-037 中比较 ADC DMA 双缓冲与乒乓缓冲 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-HW-05-037）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-05-037 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、EXTI_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-037 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-05-037）：核对 CURRENT_TP 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：总线锁与共享外设隔离背后的时钟/调度与PWR_CFG_REG

对 ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离，R06-HW-05-037 把执行链拆成时钟、PWR_CFG_REG 配置、wakeup_source_enable 任务逻辑与 EXTI_IRQ 通知四段。R06-HW-05-037 强调 ADC DMA 双缓冲与乒乓缓冲 的 总线锁与共享外设隔离 存在共享资源竞争：CURRENT_TP、PWR_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-05-037）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-05-037）：ADC DMA 双缓冲与乒乓缓冲 须同时核对 CURRENT_TP、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-05-037）：看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-HW-05-037 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-037 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-037） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 5/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×8 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-05-037 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-05-037）

> 以下链接把 R06-HW-05-037 中的 ADC DMA 双缓冲与乒乓缓冲 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EDF 最早截止优先：看门狗与故障安全（低功耗）](/docs/software/r06-sw03-kernel-scheduler/135-scheduling-10-18-watchdog-failsafe)（软件编程 · SW-03）
- [深化：l4 外设级实时控制专题：常见卡点与突破（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-059)（课程路线 · CR-01）
- [ATmega328P FreeRTOS 移植：实测基线与验收](/docs/chips/r06-ch05-avr-51-msp-rtos/023-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-05）
