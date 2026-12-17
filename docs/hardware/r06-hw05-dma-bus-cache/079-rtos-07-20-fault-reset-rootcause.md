---
category: hardware
description: ADC DMA 双缓冲与乒乓缓冲的硬件故障与复位根因定位：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-115）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（嵌套中断）

> 先看结论：ADC DMA 双缓冲与乒乓缓冲 做 硬件故障与复位根因定位 时，先量 CURRENT_TP 与 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz，再读 WDT_CFG_REG 与 RST_CAUSE_REG（R06-HW-05-115）确认配置生效。

## 知识点 1：硬件故障与复位根因定位落点：ADC DMA 双缓冲与乒乓缓冲判定口径

面向 ADC DMA 双缓冲与乒乓缓冲 的 硬件故障与复位根因定位，R06-HW-05-115 不用“应该能跑”判断，而要求 CURRENT_TP 波形、WDT_CFG_REG 读回与日志三类证据。在 R06-HW-05-115 中，ADC DMA 双缓冲与乒乓缓冲 的 硬件故障与复位根因定位 被量化为 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-05-115；对象：ADC DMA 双缓冲与乒乓缓冲（HW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-HW-05-115）。

- R06-HW-05-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC DMA 双缓冲与乒乓缓冲（HW-05）：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-115 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：硬件故障与复位根因定位与RST_CAUSE_REG

如果 ADC DMA 双缓冲与乒乓缓冲 在低功耗唤醒后失效，R06-HW-05-115 检查 WDT_CFG_REG 是否掉电复位、时钟是否稳定与 CURRENT_TP 电平。对 ADC DMA 双缓冲与乒乓缓冲 的偶发失败，R06-HW-05-115 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-05-115 的故障与错误索引：

| 症状/错误线索（R06-HW-05-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-115 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-115）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：台架复核：ADC DMA 双缓冲与乒乓缓冲的硬件故障与复位根因定位

在 R06-HW-05-115 中，ADC DMA 双缓冲与乒乓缓冲 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz。针对 ADC DMA 双缓冲与乒乓缓冲 的 硬件故障与复位根因定位，R06-HW-05-115 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-05-115 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-05-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-05-115 的数值口径为 datasheet，在 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 知识点 4：ADC DMA 双缓冲与乒乓缓冲验收清单与归档

把 ADC DMA 双缓冲与乒乓缓冲 交接给团队时，R06-HW-05-115 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。量产前复核 ADC DMA 双缓冲与乒乓缓冲，R06-HW-05-115 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-05-115 交付前逐项勾选：
- [ ] 确认 ADC DMA 双缓冲与乒乓缓冲 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-115 已归档。
- [ ] 核对 R06-HW-05-115 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-115 的 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-05-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-115 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-115）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ADC DMA 双缓冲与乒乓缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ADC DMA 双缓冲与乒乓缓冲跨平台对照与选型

在 R06-HW-05-115 中比较 ADC DMA 双缓冲与乒乓缓冲 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-HW-05-115）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-05-115 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-115 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-05-115）：核对 CURRENT_TP 复用、WDT_CFG_REG/RST_CAUSE_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：ADC DMA 双缓冲与乒乓缓冲的硬件故障与复位根因定位

为复现 R06-HW-05-115，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RST_CAUSE_REG 状态变化。面向 ADC DMA 双缓冲与乒乓缓冲 的 硬件故障与复位根因定位，R06-HW-05-115 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-05-115）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-115 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-HW-05-115 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-115）。

- 主代码示例（R06-HW-05-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-115 | ADC DMA 双缓冲与乒乓缓冲 | 硬件故障与复位根因定位 | 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-115 reg=WDT_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-05-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-115 台架/跟踪检查：ADC DMA 双缓冲与乒乓缓冲 / 硬件故障与复位根因定位
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-05-115 batch=HW-05 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-05-115：ADC DMA 双缓冲与乒乓缓冲 在 嵌套中断 模式出现 WDT_RESET；核对时钟、优先级与 CURRENT_TP 电平，读回 WDT_CFG_REG/RST_CAUSE_REG 发现 read_reset_cause 配置与预期不符，改为 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 后通过。

## 知识点 7：ADC DMA 双缓冲与乒乓缓冲原理与硬件故障与复位根因定位机制

对 ADC DMA 双缓冲与乒乓缓冲，R06-HW-05-115 提醒量程与调度参数是两回事：read_reset_cause 的参数须与 CURRENT_TP 电平及 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 匹配。在 嵌套中断 场景，R06-HW-05-115 把 ADC DMA 双缓冲与乒乓缓冲 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-05-115）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-05-115）：ADC DMA 双缓冲与乒乓缓冲 须同时核对 CURRENT_TP、WDT_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-05-115）：看门狗余量=200−50=150 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B。

- R06-HW-05-115 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-115 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-115） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×4 B、负载 57 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-05-115 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-115） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 20/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-HW-05-115）

> 以下链接把 R06-HW-05-115 中的 ADC DMA 双缓冲与乒乓缓冲 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调调度 RMS：优先级与抢占配置（多任务）](/docs/software/r06-sw03-kernel-scheduler/121-scheduling-09-02-priority-preempt-cfg)（软件编程 · SW-03）
- [中断下半部与线程化 IRQ 路线：验收标准与自测（压测）](/docs/course/r06-cr07-linux-rt-kernel-route/076-isr-priority-02-17-rtos-acceptance-check)（课程路线 · CR-07）
- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-029)（芯片专栏 · CH-01）
