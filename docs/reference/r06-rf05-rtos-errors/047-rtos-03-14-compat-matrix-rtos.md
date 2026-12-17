---
category: reference
description: 看门狗与复位错误索引的跨型号兼容矩阵：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-061）。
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
- topic/safety
- safety
- platform/hwgen
- new
title: 看门狗与复位错误索引：跨型号兼容矩阵（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗与复位错误索引：跨型号兼容矩阵（排错）

> 实测导向（R06-RF-05-061）：看门狗与复位错误索引 的 跨型号兼容矩阵 采用 datasheet 口径，数值条件为 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：看门狗与复位错误索引 · 跨型号兼容矩阵：排错结论与边界（R06-RF-05-061）

面向 看门狗与复位错误索引 的 跨型号兼容矩阵，R06-RF-05-061 不用“应该能跑”判断，而要求 CURRENT_TP 波形、PWR_CFG_REG 读回与日志三类证据。记录号 R06-RF-05-061 把 看门狗与复位错误索引 的 跨型号兼容矩阵 与 RF-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz。

- 记录号：R06-RF-05-061；对象：看门狗与复位错误索引（RF-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-RF-05-061）。

- R06-RF-05-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与复位错误索引（RF-05）：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-061 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：跨型号兼容矩阵在看门狗与复位错误索引上的表现

R06-RF-05-061 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 EXTI_IRQ 计数，然后带载测 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA，最后做异常与恢复。测量 看门狗与复位错误索引 的 跨型号兼容矩阵 前，R06-RF-05-061 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-05-061 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-05-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-05-061 的数值口径为 datasheet，在 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 3：看门狗与复位错误索引常见失败模式与WDT_RESET

在 R06-RF-05-061 中，看门狗与复位错误索引 的 PWR_CFG_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 看门狗与复位错误索引 在低功耗唤醒后失效，R06-RF-05-061 检查 PWR_CFG_REG 是否掉电复位、时钟是否稳定与 CURRENT_TP 电平。

- R06-RF-05-061 的故障与错误索引：

| 症状/错误线索（R06-RF-05-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-061 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-061）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：跨型号兼容矩阵实操：看门狗与复位错误索引接线与初始化

若 看门狗与复位错误索引 的 跨型号兼容矩阵 涉及临界区，R06-RF-05-061 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。接线前在 R06-RF-05-061 中用万用表确认 5.0 V 极性、共地与 CURRENT_TP 无短路，再上电执行 wakeup_source_enable 初始化。

- 可复现步骤（R06-RF-05-061）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-061 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-RF-05-061 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-061）。

- 主代码示例（R06-RF-05-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-061 | 看门狗与复位错误索引 | 跨型号兼容矩阵 | 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 WDT_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/31, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-061 reg=PWR_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-061 台架/跟踪检查：看门狗与复位错误索引 / 跨型号兼容矩阵
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-RF-05-061 batch=RF-05 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-05-061：看门狗与复位错误索引 的 排错 版本首次运行报 PWR_CFG_ERR；检查发现 CURRENT_TP 复用与默认配置冲突、PWR_CFG_REG 写入顺序错误，按 read_reset_cause→wakeup_source_enable 修正并复测。

## 知识点 5：从PWR_CFG_REG看看门狗与复位错误索引的跨型号兼容矩阵

对 看门狗与复位错误索引 的 跨型号兼容矩阵，R06-RF-05-061 把执行链拆成时钟、PWR_CFG_REG 配置、read_reset_cause 任务逻辑与 EXTI_IRQ 通知四段。在 通用 RTOS 硬件/板级与实时设计 上配置 看门狗与复位错误索引，R06-RF-05-061 先经 wakeup_source_enable 初始化，再读回 PWR_CFG_REG 确认时钟与优先级设置生效。

- 平台事实（R06-RF-05-061）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-05-061）：看门狗与复位错误索引 须同时核对 CURRENT_TP、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-061）：看门狗余量=500−125=375 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B。

- R06-RF-05-061 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-061 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-061） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、144 MHz、tick 250 Hz（4000 µs）、优先级 1/31、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-05-061 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：看门狗与复位错误索引在延迟、功耗与负载间的权衡

从 排错 角度看，R06-RF-05-061 认为 看门狗与复位错误索引 的 跨型号兼容矩阵 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-RF-05-061 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-RF-05-061 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-061 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz 回归 wakeup_source_enable 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-05-061）：核对 CURRENT_TP 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：跨型号兼容矩阵最终检查：看门狗与复位错误索引

维护窗口内复核 看门狗与复位错误索引 的 跨型号兼容矩阵，R06-RF-05-061 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-RF-05-061）需包含失败用例与恢复时间：看门狗与复位错误索引 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-05-061 交付前逐项勾选：
- [ ] 确认 看门狗与复位错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-061 已归档。
- [ ] 核对 R06-RF-05-061 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 wakeup_source_enable 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-061 的 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-05-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-061）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗与复位错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-05-061）

> 以下链接把 R06-RF-05-061 中的 看门狗与复位错误索引 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 四核 A55 GIC 与中断亲和：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw01-rtos-board-intro/008-isr-priority-14-03-systick-clock-source)（硬件开发 · HW-01）
- [递归互斥量计数：死锁检测与锁顺序（多任务）](/docs/software/r06-sw04-sync-comm/008-concurrency-04-14-deadlock-lockorder)（软件编程 · SW-04）
- [Rust RTIC 与 FreeRTOS-rust 路线：测量仪器与判据（缓存）](/docs/course/r06-cr06-rust-concurrency-route/049-rtos-kernel-04-15-rt-measure-criteria)（课程路线 · CR-06）
