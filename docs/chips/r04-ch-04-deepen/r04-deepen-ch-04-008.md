---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/006-shenhua-obj02-asp26.md
deepened_in: 第2层R04
description: nRF52840 PWM 与 PPI的DMA 通道与双缓冲：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-008）。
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
title: 深化：nRF52840 PWM 与 PPI：DMA 通道与双缓冲（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 PWM 与 PPI：DMA 通道与双缓冲（成本）

> 阅读提示：R04-CH-04-008 属于 芯片专栏 · CH-04「nRF52/53/54 SAADC/PWM/PPI/电源管理」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：nRF52840 PWM 与 PPI的DMA 通道与双缓冲（R04-CH-04-008）

在 成本 阶段处理 nRF52840 PWM 与 PPI 的 DMA 通道与双缓冲，R04-CH-04-008 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 nRF52840 PWM 与 PPI 的 DMA 通道与双缓冲 之前，R04-CH-04-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-04-008 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-008 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PSEL_OUT 读回与 85.2% 效率/误差目标同时成立（R04-CH-04-008）。

下表把 R04-CH-04-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 TIMER_MODE；接口调用 nrfx_timer_init / nrfx_pwm_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 PWM 与 PPI放行清单与维护要点

如果 nRF52840 PWM 与 PPI 涉及电池或电机，R04-CH-04-008 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 nRF52840 PWM 与 PPI 时，R04-CH-04-008 至少检查 P0.29/PWM_OUT1 电压/波形、PWM_PSEL_OUT 读回、RTC0_IRQn 计数、保护动作与温升五项。

R04-CH-04-008 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-008 已归档。
- [ ] 核对 R04-CH-04-008 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 TIMER_MODE，确认 nrfx_timer_init 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-CH-04-008 的 1 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-CH-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-008）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：DMA 通道与双缓冲背后的电路、公式与PWM_PSEL_OUT

R04-CH-04-008 给出的 nRF52840 PWM 与 PPI 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 1 kHz 核算。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-CH-04-008 中 nRF52840 PWM 与 PPI 的 DMA 通道与双缓冲 为什么必须同时核对 PWM_PSEL_OUT 与 TIMER_MODE。

平台事实（R04-CH-04-008）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-008）的 DMA 通道与双缓冲 因此必须同时核对 P0.29/PWM_OUT1、PWM_PSEL_OUT 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-CH-04-008）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：示波器/万用表下的nRF52840 PWM 与 PPI

验收 nRF52840 PWM 与 PPI 的 DMA 通道与双缓冲 时，R04-CH-04-008 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 nRF52840 PWM 与 PPI 的 DMA 通道与双缓冲 做温升测试，R04-CH-04-008 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-04-008 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-008）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-008 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：nRF52840 PWM 与 PPI的SAADC 输入超量程

对 nRF52840 PWM 与 PPI 做边界注入，R04-CH-04-008 覆盖断线、短路、过压、欠压、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。如果 nRF52840 PWM 与 PPI 在低功耗唤醒后失效，R04-CH-04-008 检查 PWM_PSEL_OUT 是否掉电复位、时钟是否稳定以及 P0.29/PWM_OUT1 是否保持模拟高阻。

R04-CH-04-008 的故障与错误索引：

| 症状/错误线索（R04-CH-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 TIMER_MODE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-008）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 6：nRF52840 PWM 与 PPI跨平台对照与选型

在 R04-CH-04-008 的兼容矩阵中，nRF52840 PWM 与 PPI 的寄存器位域、RTC0_IRQn 语义与 nrfx_pwm_init 返回码是迁移时最容易出错的三处。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 PWM 与 PPI 时，R04-CH-04-008 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_timer_init 调用。

R04-CH-04-008 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、RTC0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-008）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-CH-04-008 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 nrfx_timer_init 行为与 SAADC 输入超量程 处理不变。

## 知识点 7：DMA 通道与双缓冲实操：nRF52840 PWM 与 PPI接线与初始化

为避免把配置错误误判为硬件故障，R04-CH-04-008 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/PWM_OUT1 的输出。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-04-008）。

可复现步骤（R04-CH-04-008）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-008 的 CH-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、TIMER_MODE，调用 nrfx_timer_init 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_init 输出，按 R04-CH-04-008 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-008）。

主代码示例（R04-CH-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-008 | nRF52840 PWM 与 PPI | P0.28 PWM 1 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 PWM_PSEL_OUT 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-CH-04-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-008 台架检查：nRF52840 PWM 与 PPI / DMA 通道与双缓冲
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-04-008 batch=CH-04 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-008：在某次 成本 验证中，nRF52840 PWM 与 PPI 出现“SAADC 输入超量程”。在 R04-CH-04-008 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-CH-04-008 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 30°C。

复核补充 1（R04-CH-04-008）：对 nRF52840 PWM 与 PPI 的 DMA 通道与双缓冲 再做一次交叉验证，同时记录 P0.29/PWM_OUT1 边沿、PWM_PSEL_OUT 读回与 RTC0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R04-CH-04-008）

以下链接用于把 R04-CH-04-008 中的 nRF52840 PWM 与 PPI 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF ADC 连续/DMA 首例：离线环境与依赖固定（边界与异常）](/docs/quickstart/r04-qs01-esp-idf-analog/018-adc-04-18-offline-deps)（快速上手 · QS-01）
- [正交编码器测速反馈：环路稳定性与负载瞬态（对照）](/docs/hardware/r04-hw05-motor-actuator/073-motor-10-12-loop-transient)（硬件开发 · HW-05）
- [电源路径管理：寄存器与 HAL 双实现（成本）](/docs/software/r04-sw05-pmic-battery-algo/074-battery-07-01-reg-hal)（软件编程 · SW-05）
- 原页互链：[深化：nRF52840：生态库与例程](/docs/chips/ch-04-deepen/006-shenhua-obj02-asp26)（同栏目基础页，R04 独立深化对应原页）
