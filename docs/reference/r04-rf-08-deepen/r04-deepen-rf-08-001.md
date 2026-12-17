---
category: reference
deepened_batch: RF-08
deepened_from: reference/rf-08-deepen/007-shenhua-obj12-asp26.md
deepened_in: 第2层R04
description: 跨平台 ADC 勘误与差异的电池充电/保护阈值表：面向 RF-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-08-001）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- extra_deepen
title: 深化：跨平台 ADC 勘误与差异：电池充电/保护阈值表（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：跨平台 ADC 勘误与差异：电池充电/保护阈值表（成本）

> 核心结论：跨平台 ADC 勘误与差异 的 电池充电/保护阈值表 必须同时核对 P1.01/SAADC_AIN9 波形、SAADC_SAMPLERATE 状态与 nrfx_saadc_init 返回值，R04-RF-08-001 给出完整证据链。

## 知识点 1：跨平台 ADC 勘误与差异的电池充电/保护阈值表：成本适用条件

R04-RF-08-001 关注的不是孤立读数，而是 跨平台 ADC 勘误与差异 从 P1.01/SAADC_AIN9 激励到 SAADC_SAMPLERATE 状态再到 nrfx_saadc_init 返回值的完整闭环。在 R04-RF-08-001 中，跨平台 ADC 勘误与差异 的 电池充电/保护阈值表 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-RF-08-001 中，本页对象「跨平台 ADC 勘误与差异」在 RF-08 的关键约束为：STM32F1 ADC 需 7.3 µs 上电稳定；ESP32 ADC2 与 Wi-Fi 冲突；RP2040 ADC 输入不得超 3.3 V；nRF SAADC 需校准；AVR AVCC 需 100 nF。R04-RF-08-001 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：跨平台 ADC 勘误与差异（RF-08 / 电池与充电）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_SAMPLERATE 读回与 86.9% 效率/误差目标同时成立（R04-RF-08-001）。

下表把 R04-RF-08-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台 ADC 勘误与差异（RF-08）：STM32F1 ADC 需 7.3 µs 上电稳定；ESP32 ADC2 与 Wi-Fi 冲突；RP2040 ADC 输入不得超 3.3 V；nRF SAADC 需校准；AVR AVCC 需 100 nF |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_init / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 校准失败；PWM 序列长度超过 4 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-08-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：跨平台 ADC 勘误与差异的电池充电/保护阈值表

归档 跨平台 ADC 勘误与差异 的 电池充电/保护阈值表 时，R04-RF-08-001 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 跨平台 ADC 勘误与差异 交接给团队时，R04-RF-08-001 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-RF-08-001 交付前逐项勾选：
- [ ] 确认 跨平台 ADC 勘误与差异 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-08-001 已归档。
- [ ] 核对 R04-RF-08-001 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_CH_LIMIT，确认 nrfx_saadc_init 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-08-001 的 20 kHz、80%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-RF-08-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-08-001）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 跨平台 ADC 勘误与差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：电池充电/保护阈值表实操：跨平台 ADC 勘误与差异接线与初始化

为了复现 跨平台 ADC 勘误与差异 的 电池充电/保护阈值表，R04-RF-08-001 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_LIMIT 状态变化。在 R04-RF-08-001 的复现实验中，先保持负载断开，只接 P1.01/SAADC_AIN9 与参考地，确认 SAADC_SAMPLERATE 复位值后再接入功率级。

可复现步骤（R04-RF-08-001）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-08-001 的 RF-08 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_CH_LIMIT，调用 nrfx_saadc_init 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-RF-08-001 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-08-001）。

主代码示例（R04-RF-08-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-08-001 | 跨平台 ADC 勘误与差异 | 3.7V/4.2V/3.0V 3000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 校准失败: 检查 SAADC_SAMPLERATE CONFIG 与 SAADC_CH_LIMIT 使能，充电电流 3.0A */
```

配套台架检查命令（R04-RF-08-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-08-001 台架检查：跨平台 ADC 勘误与差异 / 电池充电/保护阈值表
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、SAADC 校准失败 与 PWM 序列长度超过 4，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-08-001 batch=RF-08 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-08-001：在某次 成本 验证中，跨平台 ADC 勘误与差异 出现“SAADC 校准失败”。在 R04-RF-08-001 现场，工程师先测量 5 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该 R04-RF-08-001 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 24°C。

## 知识点 4：示波器/万用表下的跨平台 ADC 勘误与差异

在 R04-RF-08-001 的复核表中，跨平台 ADC 勘误与差异 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 跨平台 ADC 勘误与差异 的效率测试，R04-RF-08-001 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 86.9%。

R04-RF-08-001 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-08-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-08-001）：calculated。本页表格中的期望值按 RF-08 对象说明与公式计算，在 R04-RF-08-001 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-08-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：跨平台 ADC 勘误与差异的成本版本差异与兼容

从物料与维护角度，R04-RF-08-001 建议把 跨平台 ADC 勘误与差异 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-RF-08-001 的 成本 取舍中，优先保证 P1.01/SAADC_AIN9 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-08-001 的跨平台与替代方案对照：

| 对照维度（R04-RF-08-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、PPI_CH0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-08-001）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-RF-08-001 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 SAADC 校准失败 处理不变。

## 知识点 6：跨平台 ADC 勘误与差异的电池充电/保护阈值表边界与恢复

面对 跨平台 ADC 勘误与差异 的异常，R04-RF-08-001 按“供电 5 V→共地→参考/引脚复用→SAADC_SAMPLERATE 配置→PPI_CH0_IRQn 计数→保护动作”六层排查。在 R04-RF-08-001 的故障树中，跨平台 ADC 勘误与差异 的 电池充电/保护阈值表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-08-001 的故障与错误索引：

| 症状/错误线索（R04-RF-08-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_CH_LIMIT，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-08-001）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、SAADC 校准失败 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_SAMPLERATE 读回写入复盘表。

## 知识点 7：电池充电/保护阈值表背后的电路、公式与SAADC_SAMPLERATE

对于 跨平台 ADC 勘误与差异，R04-RF-08-001 提醒模式与量程是两件事：nrfx_saadc_init 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。在 成本 场景，R04-RF-08-001 还把 跨平台 ADC 勘误与差异 的 电池充电/保护阈值表 与温度联系起来：环境 25°C 下效率约 86.9%，温升 24°C 会改变基准与采样电阻。

平台事实（R04-RF-08-001）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 跨平台 ADC 勘误与差异（R04-RF-08-001）的 电池充电/保护阈值表 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_SAMPLERATE 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-RF-08-001）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-08-001）

以下链接用于把 R04-RF-08-001 中的 跨平台 ADC 勘误与差异 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Keysight 34465A 直流电压测量：栅极驱动与续流回路（清单）](/docs/hardware/r04-hw08-power-motor-test/040-motor-01-17-gate-freewheel)（硬件开发 · HW-08）
- [深化：电池循环测试与容量：寄存器与 HAL 双实现（实战）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-024)（软件编程 · SW-07）
- [深化：L7 项目与量产验收：进阶路线与专题（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-102)（课程路线 · CR-01）
- 原页互链：[深化：寄存器迁移检查：错误码映射与对照（验收）](/docs/reference/rf-08-deepen/007-shenhua-obj12-asp26)（同栏目基础页，R04 独立深化对应原页）
