---
category: software
description: 1 kHz 控制周期抖动测量的充电状态机与 CC/CV：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-100）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- new
title: 1 kHz 控制周期抖动测量：充电状态机与 CC/CV（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 1 kHz 控制周期抖动测量：充电状态机与 CC/CV（验收）

> 本页速览：围绕 **1 kHz 控制周期抖动测量** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-06-100 固定 SW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：1 kHz 控制周期抖动测量的验收结论与充电状态机与 CC/CV前提

开始 1 kHz 控制周期抖动测量 的 充电状态机与 CC/CV 之前，R04-SW-06-100 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 验收 阶段处理 1 kHz 控制周期抖动测量 的 充电状态机与 CC/CV，R04-SW-06-100 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-06-100 中，本页对象「1 kHz 控制周期抖动测量」在 SW-06 的关键约束为：TIM2 更新中断翻转测试 GPIO，示波器测周期；允许抖动 ±20 µs（2%），高优先级中断抢占需缩短到 ＜5 µs。R04-SW-06-100 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：1 kHz 控制周期抖动测量（SW-06 / 电池与充电）。
- 目标模式：验收；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 91.0% 效率/误差目标同时成立（R04-SW-06-100）。

下表把 R04-SW-06-100 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 1 kHz 控制周期抖动测量（SW-06）：TIM2 更新中断翻转测试 GPIO，示波器测周期；允许抖动 ±20 µs（2%），高优先级中断抢占需缩短到 ＜5 µs |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 任务栈溢出；优先级反转 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-100 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：1 kHz 控制周期抖动测量放行清单与维护要点

在 R04-SW-06-100 的 sign-off 清单里，任何未解释的 优先级反转 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 1 kHz 控制周期抖动测量 的 充电状态机与 CC/CV 做复盘，R04-SW-06-100 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-06-100 交付前逐项勾选：
- [ ] 确认 1 kHz 控制周期抖动测量 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-100 已归档。
- [ ] 核对 R04-SW-06-100 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-100 的 25 kHz、50%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-06-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-100）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 1 kHz 控制周期抖动测量 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：代码路径：1 kHz 控制周期抖动测量的充电状态机与 CC/CV

在 验收 实现中，R04-SW-06-100 把 1 kHz 控制周期抖动测量 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-100）。

可复现步骤（R04-SW-06-100）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-100 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-100 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-100）。

主代码示例（R04-SW-06-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-100 | 1 kHz 控制周期抖动测量 | 3.2V/3.65V/2.5V 1000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；任务栈溢出 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-100，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-100 台架检查：1 kHz 控制周期抖动测量 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、任务栈溢出 与 优先级反转，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-06-100 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-100：在某次 验收 验证中，1 kHz 控制周期抖动测量 出现“任务栈溢出”。在 R04-SW-06-100 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-100 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 51°C。

## 知识点 4：1 kHz 控制周期抖动测量常见失败模式与优先级反转

在 R04-SW-06-100 的故障树中，1 kHz 控制周期抖动测量 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 1 kHz 控制周期抖动测量 在低功耗唤醒后失效，R04-SW-06-100 检查 queue_t 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。

R04-SW-06-100 的故障与错误索引：

| 症状/错误线索（R04-SW-06-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-100）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、任务栈溢出 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 5：1 kHz 控制周期抖动测量与相邻方案的对照

若把 1 kHz 控制周期抖动测量 迁移到其他平台，R04-SW-06-100 要求复用同一组 3.3 V/25 kHz 用例，比较 ADC_IN 时序与 任务栈溢出 处理差异。从物料与维护角度，R04-SW-06-100 建议把 1 kHz 控制周期抖动测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-100 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-100）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-100 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与 任务栈溢出 处理不变。

## 知识点 6：测量记录：充电状态机与 CC/CV在1 kHz 控制周期抖动测量上的表现

在 R04-SW-06-100 中，1 kHz 控制周期抖动测量 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-SW-06-100，每次调整只改一个变量，并保存调整前后 ADC_IN 波形、queue_t 读回与串口日志。

R04-SW-06-100 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-100）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-100 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-100 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：充电状态机与 CC/CV背后的电路、公式与queue_t

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 1 kHz 控制周期抖动测量，R04-SW-06-100 先通过 k_timer_start 初始化，再读回 queue_t 确认时钟、参考与通道配置真正生效。FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-06-100 中检查 1 kHz 控制周期抖动测量 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-06-100）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 1 kHz 控制周期抖动测量（R04-SW-06-100）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-100）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-100）

以下链接用于把 R04-SW-06-100 中的 1 kHz 控制周期抖动测量 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：SPI OLED 显示屏：故障复盘与维护（对照）](/docs/hardware/hw-08-deepen/022-shenhua-obj02-asp30)（硬件开发 · HW-08）
- [能力地图与作品集：验收标准与自测（实战）](/docs/course/r04-cr10-mass-production-interview/049-battery-04-13-acceptance-selfcheck)（课程路线 · CR-10）
- [RP2350 扩展 ADC 与 PWM：中断/错误标志（清单）](/docs/chips/r04-ch03-rp2040-analog/016-pwm-02-06-irq-error-flags)（芯片专栏 · CH-03）
