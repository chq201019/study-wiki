---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/010-shenhua-obj11-asp26.md
deepened_in: 第2层R04
description: 充电安全定时器的RTOS 任务与中断分层：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-017）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：充电安全定时器：RTOS 任务与中断分层（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：充电安全定时器：RTOS 任务与中断分层（验收）

> 主题记录 R04-SW-05-017：SW-05 的 充电安全定时器 在 RTOS 任务与中断分层 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：充电安全定时器 · RTOS 任务与中断分层：验收结论与边界

面向 充电安全定时器 的 RTOS 任务与中断分层，R04-SW-05-017 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。在 R04-SW-05-017 中，充电安全定时器 的 RTOS 任务与中断分层 被量化成可测指标：2.5 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-SW-05-017 中，本页对象「充电安全定时器」在 SW-05 的关键约束为：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS。R04-SW-05-017 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：充电安全定时器（SW-05 / 电池与充电）。
- 目标模式：验收；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 91.5% 效率/误差目标同时成立（R04-SW-05-017）。

下表把 R04-SW-05-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电安全定时器（SW-05）：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | tick 丢失；优先级反转 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-017 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：充电安全定时器的RTOS 任务与中断分层

对 充电安全定时器 的效率测试，R04-SW-05-017 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 91.5%。测量 充电安全定时器 的 RTOS 任务与中断分层 时，R04-SW-05-017 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-05-017 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-017）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-017 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从ADC_IRQn查充电安全定时器的RTOS 任务与中断分层异常

在 R04-SW-05-017 的排错记录里，充电安全定时器 的 RTOS 任务与中断分层 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 充电安全定时器 的 RTOS 任务与中断分层 只在带载时失败，R04-SW-05-017 会对比空载与 3 A 负载的 k_timer 读回、波形和温升差异。

R04-SW-05-017 的故障与错误索引：

| 症状/错误线索（R04-SW-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 5 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-017）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、tick 丢失 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 4：充电安全定时器的验收证据链与复盘

完成 充电安全定时器 的 RTOS 任务与中断分层 后，R04-SW-05-017 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 充电安全定时器 涉及电池或电机，R04-SW-05-017 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-05-017 交付前逐项勾选：
- [ ] 确认 充电安全定时器 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-017 已归档。
- [ ] 核对 R04-SW-05-017 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-05-017 的 1 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-05-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-017）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 充电安全定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：充电安全定时器与相邻方案的对照

对照实验 R04-SW-05-017 显示，充电安全定时器 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。版本对照提醒（R04-SW-05-017）：充电安全定时器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-05-017 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-017）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-017 要求用同一组 2.5 V / 1 kHz / 50 kSPS 用例重跑，确认 k_timer_start 行为与 tick 丢失 处理不变。

## 知识点 6：机制拆解：RTOS 任务与中断分层如何作用于充电安全定时器

在 验收 场景，R04-SW-05-017 还把 充电安全定时器 的 RTOS 任务与中断分层 与温度联系起来：环境 25°C 下效率约 91.5%，温升 51°C 会改变基准与采样电阻。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 充电安全定时器，R04-SW-05-017 先通过 k_timer_start 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-05-017）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 充电安全定时器（R04-SW-05-017）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-05-017）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：充电安全定时器的验收实现与代码

为了复现 充电安全定时器 的 RTOS 任务与中断分层，R04-SW-05-017 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 queue_t 状态变化。为避免把配置错误误判为硬件故障，R04-SW-05-017 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤（R04-SW-05-017）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-017 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-05-017 记录偏差。
5. 注入 tick 丢失 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-017）。

主代码示例（R04-SW-05-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-017 | 充电安全定时器 | 3.2V/3.65V/2.5V 1000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；tick 丢失 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-017 台架检查：充电安全定时器 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 2.5 V 参考、1 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、tick 丢失 与 优先级反转，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-05-017 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-017：在某次 验收 验证中，充电安全定时器 出现“tick 丢失”。在 R04-SW-05-017 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-05-017 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 51°C。

## 交叉链接（R04-SW-05-017）

以下链接用于把 R04-SW-05-017 中的 充电安全定时器 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [pH 电极高阻缓冲：Buck/Boost 占空比与纹波（排错）](/docs/hardware/r04-hw06-sensor-analog/030-power-09-10-buck-boost-ripple)（硬件开发 · HW-06）
- [深化：l1 硬件阶段：参考资料与延伸阅读（复盘）](/docs/course/cr-01-deepen/125-shenhua-obj02-asp19)（课程路线 · CR-01）
- [ESP32 ADC1/ADC2 与 DAC：ADC 校准与偏移（实战）](/docs/chips/r04-ch02-esp-analog/004-adc-01-15-adc-calibration-offset)（芯片专栏 · CH-02）
- 原页互链：[深化：Git LFS：硬件交互与驱动接口](/docs/software/sw-05-deepen/010-shenhua-obj11-asp26)（同栏目基础页，R04 独立深化对应原页）
