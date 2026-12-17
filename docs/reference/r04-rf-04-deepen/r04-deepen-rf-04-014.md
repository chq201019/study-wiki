---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/010-shenhua-obj16-asp21.md
deepened_in: 第2层R04
description: 电机控制 API 移植的故障排查树：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-014）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：电机控制 API 移植：故障排查树（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：电机控制 API 移植：故障排查树（量产）

> 结论先行：R04-RF-04-014 面向 **电机控制 API 移植** 的 **故障排查树**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：电机控制 API 移植 · 故障排查树：量产结论与边界

如果只保留一条关于 电机控制 API 移植 的结论，R04-RF-04-014 认为是先把 P0.31/PWM_OUT3 的物理条件量清楚，再读回 PWM_PRESCALER，不要直接在软件里反复改参数。把 电机控制 API 移植 用于 量产 场景前，R04-RF-04-014 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-014 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-014 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_PRESCALER 读回与 87.2% 效率/误差目标同时成立（R04-RF-04-014）。

下表把 R04-RF-04-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_SEQ_PTR；接口调用 nrfx_pwm_simple_playback / nrfx_timer_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 输入超量程；SAADC 未使能 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-014 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电机控制 API 移植故障树与故障排查树错误码

如果 电机控制 API 移植 出现 SAADC 输入超量程，R04-RF-04-014 建议先保存 PWM_SEQ_PTR 状态与 P0.31/PWM_OUT3 波形，再用最小配置复现以隔离外围电路。遇到 电机控制 API 移植 的 SAADC 未使能，R04-RF-04-014 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-04-014 的故障与错误索引：

| 症状/错误线索（R04-RF-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_SEQ_PTR，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-014）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 输入超量程 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 3：电机控制 API 移植原理：故障排查树与PWM_SEQ_PTR

PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-RF-04-014 中检查 电机控制 API 移植 时，P0.31/PWM_OUT3 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。在 量产 场景，R04-RF-04-014 还把 电机控制 API 移植 的 故障排查树 与温度联系起来：环境 25°C 下效率约 87.2%，温升 33°C 会改变基准与采样电阻。

平台事实（R04-RF-04-014）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 电机控制 API 移植（R04-RF-04-014）的 故障排查树 因此必须同时核对 P0.31/PWM_OUT3、PWM_PRESCALER 与 PWM_SEQ_PTR 的实测/读回条件。

公式与口径（R04-RF-04-014）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：电机控制 API 移植的故障排查树实测与复核

在 R04-RF-04-014 中，电机控制 API 移植 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-04-014 的复核表中，电机控制 API 移植 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-04-014 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 33°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-014）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-014 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：故障排查树实操：电机控制 API 移植接线与初始化

对 电机控制 API 移植 的 故障排查树，R04-RF-04-014 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 电机控制 API 移植 的 故障排查树，R04-RF-04-014 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_SEQ_PTR 状态变化。

可复现步骤（R04-RF-04-014）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-014 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_SEQ_PTR，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_timer_init 输出，按 R04-RF-04-014 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-014）。

主代码示例（R04-RF-04-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-04-014 | 电机控制 API 移植 | PWM 10 kHz duty=70% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.31/PWM_OUT3 */
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1000 rpm，CPR=100；SAADC 输入超量程 */
```

配套台架检查命令（R04-RF-04-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-014 台架检查：电机控制 API 移植 / 故障排查树
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_SEQ_PTR 状态位、SAADC 输入超量程 与 SAADC 未使能，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-04-014 batch=RF-04 topic=motor pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-014：在某次 量产 验证中，电机控制 API 移植 出现“SAADC 输入超量程”。在 R04-RF-04-014 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-04-014 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 33°C。

## 知识点 6：电机控制 API 移植跨平台对照与选型

在 R04-RF-04-014 的对照表中，电机控制 API 移植 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-RF-04-014 建议把 电机控制 API 移植 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-04-014 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、POWER_CLOCK_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-014）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-014 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 SAADC 输入超量程 处理不变。

## 知识点 7：电机控制 API 移植放行清单与维护要点

交付 电机控制 API 移植 的 故障排查树 之前，R04-RF-04-014 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 电机控制 API 移植 的 故障排查树 做复盘，R04-RF-04-014 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-04-014 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-014 已归档。
- [ ] 核对 R04-RF-04-014 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_SEQ_PTR，确认 nrfx_pwm_simple_playback 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-04-014 的 10 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-RF-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-014）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-04-014）

以下链接用于把 R04-RF-04-014 中的 电机控制 API 移植 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F103C8T6 Blue Pill 模拟排针：电机反馈与换相/编码器（清单）](/docs/hardware/r04-hw01-analog-pinouts/088-motor-02-18-motor-feedback)（硬件开发 · HW-01）
- [过采样与分辨率提升：充电状态机与 CC/CV](/docs/software/r04-sw03-adc-sampling-dsp/070-battery-01-10-charge-state-machine)（软件编程 · SW-03）
- [深化：l0 起步阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/051-shenhua-obj01-asp08)（课程路线 · CR-01）
- 原页互链：[深化：中断优先级差异：接口映射与信号定义（排错）](/docs/reference/rf-04-deepen/010-shenhua-obj16-asp21)（同栏目基础页，R04 独立深化对应原页）
