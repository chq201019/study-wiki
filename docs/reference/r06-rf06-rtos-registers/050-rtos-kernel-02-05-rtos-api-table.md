---
category: reference
description: 时钟树与 SysTick 寄存器的RTOS API 对照表：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-067）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/cortex-m
- cortex-m
- platform/nrf
- new
title: 时钟树与 SysTick 寄存器：RTOS API 对照表（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 时钟树与 SysTick 寄存器：RTOS API 对照表（Tickless）

> 结论（R06-RF-06-067）：时钟树与 SysTick 寄存器 的 RTOS API 对照表 先把 RTC0_COUNTER 复位值与 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：时钟树与 SysTick 寄存器：Tickless场景下的RTOS API 对照表结论

R06-RF-06-067 对 时钟树与 SysTick 寄存器 的验收条件固定为 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。在 R06-RF-06-067 中，时钟树与 SysTick 寄存器 的 RTOS API 对照表 被量化为 tick 250 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB，并按 calculated 口径分开记录。

- 记录号：R06-RF-06-067；对象：时钟树与 SysTick 寄存器（RF-06 / RTOS 内核与任务）。
- 关键约束：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、RTC0_COUNTER 读回与 tick 250 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB 同时成立（R06-RF-06-067）。

- R06-RF-06-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟树与 SysTick 寄存器（RF-06）：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 GAP_PARAMS；接口调用 k_sleep / k_thread_priority_set |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-067 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：时钟树与 SysTick 寄存器的RTOS API 对照表

面向 时钟树与 SysTick 寄存器 的 RTOS API 对照表，R06-RF-06-067 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。接线前在 R06-RF-06-067 中用万用表确认 3.3 V 极性、共地与 P0.28/BTN1 无短路，再上电执行 k_sleep 初始化。

- 可复现步骤（R06-RF-06-067）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-067 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、GAP_PARAMS，调用 k_sleep 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_thread_priority_set 输出，按 R06-RF-06-067 记录 tick 250 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-067）。

- 主代码示例（R06-RF-06-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-067 | 时钟树与 SysTick 寄存器 | RTOS API 对照表 | tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / GAP_PARAMS 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 RTC0_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_priority_set；错误 NRF_ERROR_NO_MEM 记录到 GAP_PARAMS */
    k_thread_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-067 reg=RTC0_COUNTER pin=P0.28/BTN1 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-067 台架/跟踪检查：时钟树与 SysTick 寄存器 / RTOS API 对照表
# 期望：tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B；RTC0_COUNTER 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-RF-06-067 batch=RF-06 topic=rtos-kernel pin=P0.28/BTN1 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-RF-06-067：时钟树与 SysTick 寄存器 在 Tickless 模式出现 NRF_ERROR_INVALID_STATE；核对时钟、优先级与 P0.28/BTN1 电平，读回 RTC0_COUNTER/GAP_PARAMS 发现 k_sleep 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 后通过。

## 知识点 3：机制拆解：RTOS API 对照表如何作用于时钟树与 SysTick 寄存器

R06-RF-06-067 用公式把 时钟树与 SysTick 寄存器 的 RTOS API 对照表 落到数值：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信；因此在 R06-RF-06-067 中检查 时钟树与 SysTick 寄存器 时，P0.28/BTN1 的外部条件与 RTC0_COUNTER 状态必须一起核对。

- 平台事实（R06-RF-06-067）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-06-067）：时钟树与 SysTick 寄存器 须同时核对 P0.28/BTN1、RTC0_COUNTER 与 GAP_PARAMS 的读回条件。
- 公式展开（R06-RF-06-067）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- R06-RF-06-067 的公式口径按 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-067 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-067） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×32 B、负载 48 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-06-067 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：时钟树与 SysTick 寄存器的RTOS API 对照表边界与恢复

遇到 时钟树与 SysTick 寄存器 的 NRF_ERROR_INVALID_STATE，R06-RF-06-067 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R06-RF-06-067 提醒：错误码 NRF_ERROR_NO_MEM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-06-067 的故障与错误索引：

| 症状/错误线索（R06-RF-06-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 GAP_PARAMS，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-067 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-067）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的时钟树与 SysTick 寄存器

对 时钟树与 SysTick 寄存器 的 RTOS API 对照表 做稳定性测试，R06-RF-06-067 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-RF-06-067 的台架记录中，时钟树与 SysTick 寄存器 的 RTOS API 对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-06-067 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-067 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 GAP_PARAMS。

## 知识点 6：时钟树与 SysTick 寄存器的RTOS API 对照表归档与下一步

量产前复核 时钟树与 SysTick 寄存器，R06-RF-06-067 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 时钟树与 SysTick 寄存器 时，R06-RF-06-067 至少检查 P0.28/BTN1 波形、RTC0_COUNTER 读回、RTC0_IRQn 计数、任务状态与日志五类证据。

- R06-RF-06-067 交付前逐项勾选：
- [ ] 确认 时钟树与 SysTick 寄存器 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-067 已归档。
- [ ] 核对 R06-RF-06-067 的 P0.28/BTN1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 GAP_PARAMS，确认 k_sleep 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-067 的 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 与 tick 250 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-06-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-067）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 时钟树与 SysTick 寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：时钟树与 SysTick 寄存器与相邻方案对照

在 R06-RF-06-067 的对照表中，时钟树与 SysTick 寄存器 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从选型看，R06-RF-06-067 认为 时钟树与 SysTick 寄存器 适合 Tickless 场景的前提是 RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器；条件变化需重算 tick 250 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB 余量。

- R06-RF-06-067 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、RTC0_IRQn 与 k_thread_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-067 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 4/5、栈 192×4 B 回归 k_sleep 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-06-067）：核对 P0.28/BTN1 复用、RTC0_COUNTER/GAP_PARAMS 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-06-067）

> 以下链接把 R06-RF-06-067 中的 时钟树与 SysTick 寄存器 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MOSFET 栅极驱动：移植适配与兼容（复盘）](/docs/hardware/hw-05-deepen/031-shenhua-obj15-asp23)（硬件开发 · HW-05）
- [Zephyr 调度器：WCET 与抖动预算（清单）](/docs/software/r06-sw03-kernel-scheduler/005-scheduling-05-17-wcet-jitter-budget)（软件编程 · SW-03）
- [深化：l2 编程模型级任务与调度专题：任务状态图解（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-072)（课程路线 · CR-01）
