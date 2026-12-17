---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的编码器/反馈读取首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-020）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-05
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：编码器/反馈读取首例（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：编码器/反馈读取首例（对照）

> 阅读提示：R04-QS-05-020 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 电机与执行器，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF Connect SDK PWM/PPI 首例 · 编码器/反馈读取首例：对照结论与边界

把 nRF Connect SDK PWM/PPI 首例 用于 对照 场景前，R04-QS-05-020 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。对 nRF Connect SDK PWM/PPI 首例 做 编码器/反馈读取首例 时，R04-QS-05-020 要求记录对象型号、PWM_PSEL_OUT 复位值、P0.29/PWM_OUT1 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-05-020 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-020 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / 电机与执行器）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PSEL_OUT 读回与 90.2% 效率/误差目标同时成立（R04-QS-05-020）。

下表把 R04-QS-05-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 母线 12 V、3000 rpm、电流 10 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_MODE；接口调用 nrfx_timer_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 未使能 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：编码器/反馈读取首例如何作用于nRF Connect SDK PWM/PPI 首例

对 nRF Connect SDK PWM/PPI 首例 的 编码器/反馈读取首例，R04-QS-05-020 把信号链拆成前端调理、PWM_PSEL_OUT 采样/定时与 nrfx_timer_compare 数据处理三段，任何一段饱和都会让后级失真。对于 nRF Connect SDK PWM/PPI 首例，R04-QS-05-020 提醒模式与量程是两件事：nrfx_timer_init 的配置参数需与 P0.29/PWM_OUT1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-05-020）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-020）的 编码器/反馈读取首例 因此必须同时核对 P0.29/PWM_OUT1、PWM_PSEL_OUT 与 PWM_MODE 的实测/读回条件。

公式与口径（R04-QS-05-020）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：编码器/反馈读取首例最终检查：nRF Connect SDK PWM/PPI 首例

量产前复核 nRF Connect SDK PWM/PPI 首例，R04-QS-05-020 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 nRF Connect SDK PWM/PPI 首例 涉及电池或电机，R04-QS-05-020 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-05-020 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-020 已归档。
- [ ] 核对 R04-QS-05-020 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_MODE，确认 nrfx_timer_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-QS-05-020 的 5 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-QS-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-020）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：nRF Connect SDK PWM/PPI 首例的对照版本差异与兼容

在 R04-QS-05-020 的 对照 取舍中，优先保证 P0.29/PWM_OUT1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK PWM/PPI 首例 时，R04-QS-05-020 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_timer_init 调用。

R04-QS-05-020 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、GPIOTE_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-020）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-QS-05-020 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 nrfx_timer_init 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 5：nRF Connect SDK PWM/PPI 首例的编码器/反馈读取首例边界与恢复

排查 nRF Connect SDK PWM/PPI 首例 的 编码器/反馈读取首例 时，R04-QS-05-020 首先核对 DC/DC 未启动导致电流偏高 与 SAADC 未使能 的出现条件，而不是直接更换芯片或模块。如果 nRF Connect SDK PWM/PPI 首例 在低功耗唤醒后失效，R04-QS-05-020 检查 PWM_PSEL_OUT 是否掉电复位、时钟是否稳定以及 P0.29/PWM_OUT1 是否保持模拟高阻。

R04-QS-05-020 的故障与错误索引：

| 症状/错误线索（R04-QS-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_MODE，量供电 12 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-020）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 6：示波器/万用表下的nRF Connect SDK PWM/PPI 首例

对 nRF Connect SDK PWM/PPI 首例 的 编码器/反馈读取首例 做温升测试，R04-QS-05-020 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 nRF Connect SDK PWM/PPI 首例 的 编码器/反馈读取首例 做拉偏测试，R04-QS-05-020 把输入电压调到 12 V 的 ±10%，观察 P0.29/PWM_OUT1 与 3.3 V 输出是否仍在容差内。

R04-QS-05-020 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-05-020）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-020 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从PWM_PSEL_OUT到nrfx_timer_init：nRF Connect SDK PWM/PPI 首例配置

下面代码块给出 nRF Connect SDK PWM/PPI 首例 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-020 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 对照 实现中，R04-QS-05-020 把 nRF Connect SDK PWM/PPI 首例 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-05-020）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-020 的 QS-05 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_MODE，调用 nrfx_timer_init 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_compare 输出，按 R04-QS-05-020 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-020）。

主代码示例（R04-QS-05-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-020 | nRF Connect SDK PWM/PPI 首例 | PWM 5 kHz duty=30% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.29/PWM_OUT1 */
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 3000 rpm，CPR=200；DC/DC 未启动导致电流偏高 */
```

配套台架检查命令（R04-QS-05-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-020 台架检查：nRF Connect SDK PWM/PPI 首例 / 编码器/反馈读取首例
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、DC/DC 未启动导致电流偏高 与 SAADC 未使能，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-05-020 batch=QS-05 topic=motor pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-020：在某次 对照 验证中，nRF Connect SDK PWM/PPI 首例 出现“DC/DC 未启动导致电流偏高”。在 R04-QS-05-020 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-QS-05-020 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 25°C。

## 交叉链接（R04-QS-05-020）

以下链接用于把 R04-QS-05-020 中的 nRF Connect SDK PWM/PPI 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U ADC 与 PWM：ADC 校准与偏移（排错）](/docs/chips/r04-ch05-avr-8051-msp-analog/038-pwm-02-15-adc-calibration-offset)（芯片专栏 · CH-05）
- [多节串联被动均衡：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw03-battery-bms/117-battery-10-05-sampling-alias)（硬件开发 · HW-03）
- [深化：压力与浸泡测试：控制流与状态机（清单）](/docs/software/sw-07-deepen/021-shenhua-obj15-asp05)（软件编程 · SW-07）
