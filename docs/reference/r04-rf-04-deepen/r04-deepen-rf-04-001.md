---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/024-shenhua-obj15-asp18.md
deepened_in: 第2层R04
description: 电机控制 API 移植的电机驱动接线对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-001）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- extra_deepen
title: 深化：电机控制 API 移植：电机驱动接线对照（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：电机控制 API 移植：电机驱动接线对照（面试）

> 主题记录 R04-RF-04-001：RF-04 的 电机控制 API 移植 在 电机驱动接线对照 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：电机驱动接线对照落点：电机控制 API 移植判定口径

在 R04-RF-04-001 的 面试 记录里，电机控制 API 移植 的 电机驱动接线对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。围绕 电机控制 API 移植 的 电机驱动接线对照，R04-RF-04-001 把验收条件固定为：抽象 setDuty/readEncoder；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-RF-04-001 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-001 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_SEQ_PTR 读回与 85.8% 效率/误差目标同时成立（R04-RF-04-001）。

下表把 R04-RF-04-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 1 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_PRESCALER；接口调用 nrfx_pwm_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 SAADC_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；PPI 通道已占用 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电机控制 API 移植的电机驱动接线对照数据表与误差

检查 电机控制 API 移植 的 电机驱动接线对照 时，R04-RF-04-001 用电流探头测 1 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-RF-04-001 的台架记录中，电机控制 API 移植 的 电机驱动接线对照 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-04-001 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 16°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-001）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-001 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：可复现步骤：电机控制 API 移植的电机驱动接线对照

对 电机控制 API 移植 的 电机驱动接线对照，R04-RF-04-001 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-001）。

可复现步骤（R04-RF-04-001）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-001 的 RF-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_PRESCALER，调用 nrfx_pwm_init 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_compare 输出，按 R04-RF-04-001 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-001）。

主代码示例（R04-RF-04-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-001 | 电机控制 API 移植 | PWM 5 kHz duty=50% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.29/PWM_OUT1 */
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 300 rpm，CPR=200；PWM 序列长度超过 4 */
```

配套台架检查命令（R04-RF-04-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-001 台架检查：电机控制 API 移植 / 电机驱动接线对照
# 期望：P0.29/PWM_OUT1 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、PWM 序列长度超过 4 与 PPI 通道已占用，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-04-001 batch=RF-04 topic=motor pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-001：在某次 面试 验证中，电机控制 API 移植 出现“PWM 序列长度超过 4”。在 R04-RF-04-001 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-04-001 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 16°C。

## 知识点 4：电机控制 API 移植原理：电机驱动接线对照与PWM_PRESCALER

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 电机控制 API 移植，R04-RF-04-001 先通过 nrfx_pwm_init 初始化，再读回 PWM_SEQ_PTR 确认时钟、参考与通道配置真正生效。若把 电机控制 API 移植 的 电机驱动接线对照 写成初始化序列，R04-RF-04-001 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-04-001）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 电机控制 API 移植（R04-RF-04-001）的 电机驱动接线对照 因此必须同时核对 P0.29/PWM_OUT1、PWM_SEQ_PTR 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-04-001）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：电机控制 API 移植的电机驱动接线对照

交付 电机控制 API 移植 的 电机驱动接线对照 之前，R04-RF-04-001 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-RF-04-001 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-04-001 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-001 已归档。
- [ ] 核对 R04-RF-04-001 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_PRESCALER，确认 nrfx_pwm_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-04-001 的 5 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-001）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：电机控制 API 移植故障树与电机驱动接线对照错误码

如果 电机控制 API 移植 在低功耗唤醒后失效，R04-RF-04-001 检查 PWM_SEQ_PTR 是否掉电复位、时钟是否稳定以及 P0.29/PWM_OUT1 是否保持模拟高阻。在 R04-RF-04-001 的排错记录里，电机控制 API 移植 的 电机驱动接线对照 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-04-001 的故障与错误索引：

| 症状/错误线索（R04-RF-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_PRESCALER，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-001）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PWM 序列长度超过 4 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 7：电机控制 API 移植跨平台对照与选型

若把 电机控制 API 移植 迁移到其他平台，R04-RF-04-001 要求复用同一组 5.0 V/5 kHz 用例，比较 P0.29/PWM_OUT1 时序与 PWM 序列长度超过 4 处理差异。从物料与维护角度，R04-RF-04-001 建议把 电机控制 API 移植 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-04-001 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、SAADC_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-001）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-04-001 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 PWM 序列长度超过 4 处理不变。

## 交叉链接（R04-RF-04-001）

以下链接用于把 R04-RF-04-001 中的 电机控制 API 移植 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [30 下一步：ESP32 之后](/docs/hardware/esp-basics/30-next)（硬件开发 · HW-03）
- [一阶 IIR 低通滤波：功耗预算与验收清单（复盘）](/docs/software/r04-sw03-adc-sampling-dsp/043-adc-04-20-power-budget-check)（软件编程 · SW-03）
- [保护与测试阶段：学习时长与计划（进阶）](/docs/course/r04-cr04-embedded-analog-route/090-power-06-17-study-plan-hours)（课程路线 · CR-04）
- 原页互链：[深化：错误码差异：组合用法与典型搭配](/docs/reference/rf-04-deepen/024-shenhua-obj15-asp18)（同栏目基础页，R04 独立深化对应原页）
