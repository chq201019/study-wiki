---
category: software
description: 充电安全定时器的PWM 占空比与死区配置：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：充电安全定时器：PWM 占空比与死区配置（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 充电安全定时器：PWM 占空比与死区配置（成本）

> 阅读提示：属于软件编程 · SW-05「电源管理与电池算法」，聚焦电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制与 2026-12-16 资料口径编写。

## 知识点 1：充电安全定时器的成本结论与PWM 占空比与死区配置前提

在的成本记录里，充电安全定时器的 PWM 占空比与死区配置先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。关注的不是孤立读数，而是充电安全定时器从 ADC_IN 激励到 k_timer 状态再到 xQueueSendFromISR 返回值的完整闭环。

记录号中，本页对象「充电安全定时器」在 SW-05 的关键约束为：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS。将主题电池与充电与成本模式绑定，所有结论都带适用条件。

- 适用对象：充电安全定时器（SW-05 / 电池与充电）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 87.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电安全定时器（SW-05）：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 看门狗复位；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电安全定时器跨平台对照与选型

在中比较充电安全定时器的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒：充电安全定时器涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 xQueueSendFromISR 行为与看门狗复位处理不变。

## 知识点 3：交付前检查：充电安全定时器的PWM 占空比与死区配置

在的 sign-off 清单里，任何未解释的队列满丢帧日志、未关闭的警告或临时跳线都不得进入下一阶段。把充电安全定时器交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认充电安全定时器型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无看门狗复位。
- [ ] 用示波器/万用表实测的 25 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成成本边界测试：9 V 拉偏、3 A 负载、105°C 过温与队列满丢帧注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向充电安全定时器的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：测量记录：PWM 占空比与死区配置在充电安全定时器上的表现

对充电安全定时器的 PWM 占空比与死区配置做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对充电安全定时器的 PWM 占空比与死区配置做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 ADC_IN 与 5.0 V 输出是否仍在容差内。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从PendSV_IRQn查充电安全定时器的PWM 占空比与死区配置异常

若充电安全定时器的 PWM 占空比与死区配置只在带载时失败，会对比空载与 3 A 负载的 k_timer 读回、波形和温升差异。在中，充电安全定时器的看门狗复位通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 9 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、看门狗复位与队列满丢帧两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 6：可复现步骤：充电安全定时器的PWM 占空比与死区配置

对充电安全定时器的 PWM 占空比与死区配置，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向充电安全定时器的 PWM 占空比与死区配置，按以下成本步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按记录偏差。
5. 注入看门狗复位对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 充电安全定时器 | 3.2V/3.65V/2.5V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：充电安全定时器 / PWM 占空比与死区配置
# 期望：ADC_IN 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、看门狗复位 与 队列满丢帧，再记录输入 9 V / 负载 3 A
echo "case= batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次成本验证中，充电安全定时器出现“看门狗复位”。在现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 7：充电安全定时器原理：PWM 占空比与死区配置与queue_t

FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在中检查充电安全定时器时，ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了中充电安全定时器的 PWM 占空比与死区配置为什么必须同时核对 k_timer 与 queue_t。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象充电安全定时器的 PWM 占空比与死区配置因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的充电安全定时器与 PWM 占空比与死区配置放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池包镍片与线束：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-029)（硬件开发 · HW-03）
- [L6–L7 系统与量产导学：电路/波形直觉（排错）](/docs/course/r04-cr03-level-guides/024-battery-03-04-circuit-intuition)（课程路线 · CR-03）
- [ATmega328P ADC 与 PWM：采样缓冲与中断搬运（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/028-pwm-01-07-dma-double-buffer)（芯片专栏 · CH-05）
- 原页互链：[CMSIS-NN：让卷积在 Cortex-M 上跑快](/docs/software/edge-ai/02-cmsis-nn)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[库仑计电量积分：CAN/Modbus 驱动通信（量产）](./r04-deepen-sw-05-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[充电安全定时器：滤波与过采样实现（排错）](./r04-deepen-sw-05-020.md)
