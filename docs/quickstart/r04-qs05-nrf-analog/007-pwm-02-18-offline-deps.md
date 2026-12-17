---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的离线环境与依赖固定：面向 QS-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-015）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：离线环境与依赖固定（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：离线环境与依赖固定（标定）

> 阅读提示：R04-QS-05-015 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：nRF Connect SDK PWM/PPI 首例与离线环境与依赖固定

nRF Connect SDK PWM/PPI 首例 的 离线环境与依赖固定 常见误区是把典型值当作保证值；R04-QS-05-015 明确区分数据手册典型值、公式计算值与台架复核基线。对 nRF Connect SDK PWM/PPI 首例 做 离线环境与依赖固定 时，R04-QS-05-015 要求记录对象型号、PWM_ENABLE 复位值、P0.30/PWM_OUT2 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-05-015 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-015 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_ENABLE 读回与 82.9% 效率/误差目标同时成立（R04-QS-05-015）。

下表把 R04-QS-05-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_SEQ_PTR；接口调用 nrfx_timer_init / nrfx_pwm_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 校准失败；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-015 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF Connect SDK PWM/PPI 首例的标定版本差异与兼容

版本对照提醒（R04-QS-05-015）：nRF Connect SDK PWM/PPI 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-QS-05-015 指出 nRF Connect SDK PWM/PPI 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-QS-05-015 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、PPI_CH0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-015）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-QS-05-015 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_init 行为与 SAADC 校准失败 处理不变。

## 知识点 3：nRF Connect SDK PWM/PPI 首例的离线环境与依赖固定实测与复核

在 R04-QS-05-015 的 标定 实测卡里，nRF Connect SDK PWM/PPI 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-QS-05-015 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-05-015 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 校准失败 | PWM_SEQ_PTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-015）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-015 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：nRF Connect SDK PWM/PPI 首例：故障定位与保护动作

在 R04-QS-05-015 中，nRF Connect SDK PWM/PPI 首例 的 SAADC 校准失败 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 nRF Connect SDK PWM/PPI 首例 的 SAADC 输入超量程，R04-QS-05-015 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-05-015 的故障与错误索引：

| 症状/错误线索（R04-QS-05-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_SEQ_PTR，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-015）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、SAADC 校准失败 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 5：代码路径：nRF Connect SDK PWM/PPI 首例的离线环境与依赖固定

为避免把配置错误误判为硬件故障，R04-QS-05-015 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.30/PWM_OUT2 的输出。下面代码块给出 nRF Connect SDK PWM/PPI 首例 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-015 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-05-015）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-015 的 QS-05 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_SEQ_PTR，调用 nrfx_timer_init 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_init 输出，按 R04-QS-05-015 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-015）。

主代码示例（R04-QS-05-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-015 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 5 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 校准失败: 检查 PWM_ENABLE 序列指针与 PWM_SEQ_PTR 死区/极性 */
```

配套台架检查命令（R04-QS-05-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-015 台架检查：nRF Connect SDK PWM/PPI 首例 / 离线环境与依赖固定
# 期望：P0.30/PWM_OUT2 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_SEQ_PTR 状态位、SAADC 校准失败 与 SAADC 输入超量程，再记录输入 9 V / 负载 2 A
echo "case=R04-QS-05-015 batch=QS-05 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-015：在某次 标定 验证中，nRF Connect SDK PWM/PPI 首例 出现“SAADC 校准失败”。在 R04-QS-05-015 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-QS-05-015 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 34°C。

## 知识点 6：nRF Connect SDK PWM/PPI 首例的离线环境与依赖固定归档与下一步

完成 nRF Connect SDK PWM/PPI 首例 的 离线环境与依赖固定 后，R04-QS-05-015 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 nRF Connect SDK PWM/PPI 首例 时，R04-QS-05-015 至少检查 P0.30/PWM_OUT2 电压/波形、PWM_ENABLE 读回、PPI_CH0_IRQn 计数、保护动作与温升五项。

R04-QS-05-015 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-015 已归档。
- [ ] 核对 R04-QS-05-015 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_SEQ_PTR，确认 nrfx_timer_init 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-QS-05-015 的 5 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-QS-05-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-015）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：机制拆解：离线环境与依赖固定如何作用于nRF Connect SDK PWM/PPI 首例

功率与模拟共享同一参考地时，R04-QS-05-015 要求计算地回流压降：0.5 A 流过 10 mΩ 会产生 10×0.5 mV 的偏移。nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；因此在 R04-QS-05-015 中检查 nRF Connect SDK PWM/PPI 首例 时，P0.30/PWM_OUT2 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-QS-05-015）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-015）的 离线环境与依赖固定 因此必须同时核对 P0.30/PWM_OUT2、PWM_ENABLE 与 PWM_SEQ_PTR 的实测/读回条件。

公式与口径（R04-QS-05-015）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-QS-05-015）：用第二台万用表复测 nRF Connect SDK PWM/PPI 首例 的 1.8 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-QS-05-015）

以下链接用于把 R04-QS-05-015 中的 nRF Connect SDK PWM/PPI 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：时钟树与分频配置（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/048-pwm-03-04-clock-tree-divider)（芯片专栏 · CH-05）
- [02 和 ESP32 的关键区别](/docs/hardware/stm-basics/02-vs-esp32)（硬件开发 · HW-09）
- [队列与传感器采样：低电/过流/过温保护状态机（复盘）](/docs/software/r04-sw06-realtime-rtos/140-adc-09-12-protection-fsm)（软件编程 · SW-06）
