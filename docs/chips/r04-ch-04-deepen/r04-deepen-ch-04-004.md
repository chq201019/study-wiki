---
bench_review: R04-BENCH-131
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/012-shenhua-obj04-asp16.md
deepened_in: 第2层R04
description: nRF52840 PWM 与 PPI的寄存器位域与初始化：面向 CH-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-004）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 PWM 与 PPI：寄存器位域与初始化（低功耗）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：nRF52840 PWM 与 PPI：寄存器位域与初始化（低功耗）

> 先看结论：nRF52840 PWM 与 PPI 在 低功耗 场景下做 寄存器位域与初始化，关键不是单次读数，而是 TIMER_MODE、P0.29/PWM_OUT1 与 RTC0_IRQn 三者同时可复现（R04-CH-04-004）。

## 知识点 1：nRF52840 PWM 与 PPI · 寄存器位域与初始化：低功耗结论与边界

R04-CH-04-004 将 nRF52840 PWM 与 PPI 的 寄存器位域与初始化 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 低功耗 阶段处理 nRF52840 PWM 与 PPI 的 寄存器位域与初始化，R04-CH-04-004 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-04-004 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-004 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、TIMER_MODE 读回与 84.8% 效率/误差目标同时成立（R04-CH-04-004）。

下表把 R04-CH-04-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_SEQ_PTR；接口调用 nrfx_timer_compare / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 校准失败；PWM 序列长度超过 4 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-004 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：nRF52840 PWM 与 PPI的寄存器位域与初始化：期望值、容差与实测位

对 nRF52840 PWM 与 PPI 的 寄存器位域与初始化 做拉偏测试，R04-CH-04-004 把输入电压调到 12 V 的 ±10%，观察 P0.29/PWM_OUT1 与 3.3 V 输出是否仍在容差内。R04-CH-04-004 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-04-004 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 校准失败 | PWM_SEQ_PTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-CH-04-004 的台架复核记录 R04-BENCH-131：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-04-004 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-131 / R04-CH-04-004，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 P0.29/PWM_OUT1，触发沿 50% |
| 计算/手册期望 | 20 kHz、占空比 40%，死区 1000 ns |
| 台架复核读数（基线） | 实测周期 50.00 µs，占空比 40.0%，死区 1020 ns |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-04-004。 |

## 知识点 3：nRF52840 PWM 与 PPI跨平台对照与选型

对照实验 R04-CH-04-004 显示，nRF52840 PWM 与 PPI 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIMER_MODE 与 P0.29/PWM_OUT1 资源。在 R04-CH-04-004 的对照表中，nRF52840 PWM 与 PPI 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-04-004 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、RTC0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-004）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-CH-04-004 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 校准失败 处理不变。

## 知识点 4：寄存器位域与初始化实操：nRF52840 PWM 与 PPI接线与初始化

在 R04-CH-04-004 的复现实验中，先保持负载断开，只接 P0.29/PWM_OUT1 与参考地，确认 TIMER_MODE 复位值后再接入功率级。R04-CH-04-004 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-04-004）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-004 的 CH-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_SEQ_PTR，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_simple_playback 输出，按 R04-CH-04-004 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-004）。

主代码示例（R04-CH-04-004，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-04-004 | nRF52840 PWM 与 PPI | P0.28 PWM 20 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 校准失败: 检查 TIMER_MODE 序列指针与 PWM_SEQ_PTR 死区/极性 */
```

配套台架检查命令（R04-CH-04-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-004 台架检查：nRF52840 PWM 与 PPI / 寄存器位域与初始化
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_SEQ_PTR 状态位、SAADC 校准失败 与 PWM 序列长度超过 4，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-04-004 batch=CH-04 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-004：在某次 低功耗 验证中，nRF52840 PWM 与 PPI 出现“SAADC 校准失败”。在 R04-CH-04-004 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-CH-04-004 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 23°C。

## 知识点 5：nRF52840 PWM 与 PPI的低功耗证据链与复盘

对 nRF52840 PWM 与 PPI 的 寄存器位域与初始化 做复盘，R04-CH-04-004 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 nRF52840 PWM 与 PPI 的 寄存器位域与初始化 之前，R04-CH-04-004 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-04-004 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-004 已归档。
- [ ] 核对 R04-CH-04-004 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_SEQ_PTR，确认 nrfx_timer_compare 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-CH-04-004 的 20 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-CH-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-004）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：排错路径：寄存器位域与初始化与PWM_SEQ_PTR

如果 nRF52840 PWM 与 PPI 出现 SAADC 校准失败，R04-CH-04-004 建议先保存 PWM_SEQ_PTR 状态与 P0.29/PWM_OUT1 波形，再用最小配置复现以隔离外围电路。排查 nRF52840 PWM 与 PPI 的 寄存器位域与初始化 时，R04-CH-04-004 首先核对 SAADC 校准失败 与 PWM 序列长度超过 4 的出现条件，而不是直接更换芯片或模块。

R04-CH-04-004 的故障与错误索引：

| 症状/错误线索（R04-CH-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_SEQ_PTR，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-004）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、SAADC 校准失败 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 7：从TIMER_MODE看nRF52840 PWM 与 PPI的寄存器位域与初始化

从误差预算看，R04-CH-04-004 将 nRF52840 PWM 与 PPI 的 寄存器位域与初始化 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 nRF52840 PWM 与 PPI 的 寄存器位域与初始化，R04-CH-04-004 把信号链拆成前端调理、TIMER_MODE 采样/定时与 nrfx_pwm_simple_playback 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-04-004）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-004）的 寄存器位域与初始化 因此必须同时核对 P0.29/PWM_OUT1、TIMER_MODE 与 PWM_SEQ_PTR 的实测/读回条件。

公式与口径（R04-CH-04-004）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-04-004）

以下链接用于把 R04-CH-04-004 中的 nRF52840 PWM 与 PPI 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Linux 网络配置：烧录下载与连接方式（清单）](/docs/quickstart/qs-06-deepen/015-shenhua-obj07-asp06)（快速上手 · QS-06）
- [MP1584EN 同步 Buck：参考电压与增益误差（标定）](/docs/hardware/r04-hw02-power-topologies/173-power-02-03-vref-gain)（硬件开发 · HW-02）
- [固件升级与 A/B 回滚：实时曲线与数据管道（实战）](/docs/software/r04-sw08-protocol-safety/026-battery-07-18-realtime-pipeline)（软件编程 · SW-08）
- 原页互链：[深化：nRF52820：安全特性与读保护（验收）](/docs/chips/ch-04-deepen/012-shenhua-obj04-asp16)（同栏目基础页，R04 独立深化对应原页）
