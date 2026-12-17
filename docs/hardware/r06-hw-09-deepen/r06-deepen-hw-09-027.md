---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/10-clock.mdx
deepened_in: 第2层R06
description: 地回流与 ADC 采样的ADC/比较器触发与时序：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-027）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- platform/hwgen
- extra_deepen
title: 深化：地回流与 ADC 采样：ADC/比较器触发与时序（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：地回流与 ADC 采样：ADC/比较器触发与时序（低功耗）

> 工程提醒：R06-HW-09-027 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：边界先行：地回流与 ADC 采样的ADC/比较器触发与时序（R06-HW-09-027）

在 R06-HW-09-027 中，地回流与 ADC 采样 的 ADC/比较器触发与时序 被量化为 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA，并按 datasheet 口径分开记录。地回流与 ADC 采样 在 R06-HW-09-027 里的关键约束是 ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚；该约束决定了 ADC/比较器触发与时序 的可行边界与测量方法。

- 记录号：R06-HW-09-027；对象：地回流与 ADC 采样（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-09-027）。

- R06-HW-09-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 地回流与 ADC 采样（HW-09）：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-027 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC/比较器触发与时序选型：地回流与 ADC 采样的替代与边界

版本对照提醒（R06-HW-09-027）：地回流与 ADC 采样 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从维护角度，R06-HW-09-027 建议把 地回流与 ADC 采样 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-09-027 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-027 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 wakeup_source_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-09-027）：核对 WDI 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：地回流与 ADC 采样的ADC/比较器触发与时序

为复现 R06-HW-09-027，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CFG_REG 状态变化。R06-HW-09-027 将 地回流与 ADC 采样 的 ADC/比较器触发与时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-09-027）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-027 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-HW-09-027 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-027）。

- 主代码示例（R06-HW-09-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-027 | 地回流与 ADC 采样 | ADC/比较器触发与时序 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 PWR_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/32, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-027 reg=RST_CAUSE_REG pin=WDI irq=EXTI_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-027 台架/跟踪检查：地回流与 ADC 采样 / ADC/比较器触发与时序
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-09-027 batch=HW-09 topic=rtos pin=WDI irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-027：地回流与 ADC 采样 的 低功耗 版本首次运行报 WDT_RESET；检查发现 WDI 复用与默认配置冲突、RST_CAUSE_REG 写入顺序错误，按 wdt_feed→wakeup_source_enable 修正并复测。

## 知识点 4：地回流与 ADC 采样的ADC/比较器触发与时序实测与复核（R06-HW-09-027）

测量 地回流与 ADC 采样 的 ADC/比较器触发与时序 前，R06-HW-09-027 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。针对 地回流与 ADC 采样 的 ADC/比较器触发与时序，R06-HW-09-027 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-09-027 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-027 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 5：地回流与 ADC 采样放行清单与维护要点

量产前复核 地回流与 ADC 采样，R06-HW-09-027 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，R06-HW-09-027 在文档中写明 RST_CAUSE_REG 的敏感位、WDI 的复用冲突与 WDT_RESET 的恢复步骤。

- R06-HW-09-027 交付前逐项勾选：
- [ ] 确认 地回流与 ADC 采样 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-027 已归档。
- [ ] 核对 R06-HW-09-027 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 wakeup_source_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-027 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-027）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 地回流与 ADC 采样 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：ADC/比较器触发与时序与PWR_CFG_REG

对 地回流与 ADC 采样 的 ADC/比较器触发与时序 看门狗复位，R06-HW-09-027 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-09-027 中，地回流与 ADC 采样 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-09-027 的故障与错误索引：

| 症状/错误线索（R06-HW-09-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WDI 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-027 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-027）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 7：地回流与 ADC 采样原理：ADC/比较器触发与时序与PWR_CFG_REG

R06-HW-09-027 给出的 地回流与 ADC 采样 关键条件是 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。从 RST_CAUSE_REG 位域看，R06-HW-09-027 将 地回流与 ADC 采样 的 ADC/比较器触发与时序 归因于优先级编码、时钟源选择与 PWR_CFG_REG 使能位三项。

- 平台事实（R06-HW-09-027）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-027）：地回流与 ADC 采样 须同时核对 WDI、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-027）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 384 B。

- R06-HW-09-027 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-027 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-027） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 12/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-09-027 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 12/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-HW-09-027）

> 以下链接把 R06-HW-09-027 中的 地回流与 ADC 采样 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：LwIP 任务与邮箱划分：队列与消息缓冲（验收）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-019)（软件编程 · SW-08）
- [深化：l6 系统阶段：团队协作与版本管理（实战）](/docs/course/cr-01-deepen/167-shenhua-obj07-asp24)（课程路线 · CR-01）
- [RP2040 PIO 与中断优先级：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/033-isr-priority-05-06-lowpower-wake-modes)（芯片专栏 · CH-03）
- 原页互链：[10 时钟树与时基](/docs/hardware/stm-basics/10-clock)（同栏目基础页，R06 独立深化对应原页）
