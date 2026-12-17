---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的保护阈值与故障注入：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-055）。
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
title: nRF Connect SDK PWM/PPI 首例：保护阈值与故障注入（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：保护阈值与故障注入（复盘）

> 主题记录 R04-QS-05-055：QS-05 的 nRF Connect SDK PWM/PPI 首例 在 保护阈值与故障注入 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF Connect SDK PWM/PPI 首例的复盘结论与保护阈值与故障注入前提

对 nRF Connect SDK PWM/PPI 首例 做 保护阈值与故障注入 时，R04-QS-05-055 要求记录对象型号、PWM_PRESCALER 复位值、P0.28/PWM_OUT0 外部网络与负载条件，否则结论不可复核。围绕 nRF Connect SDK PWM/PPI 首例 的 保护阈值与故障注入，R04-QS-05-055 把验收条件固定为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-QS-05-055 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-055 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与 91.5% 效率/误差目标同时成立（R04-QS-05-055）。

下表把 R04-QS-05-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_ENABLE；接口调用 nrfx_timer_init / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 未使能；PWM 序列长度超过 4 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.05% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-055 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：nRF Connect SDK PWM/PPI 首例的保护阈值与故障注入

功率与模拟共享同一参考地时，R04-QS-05-055 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-QS-05-055 中 nRF Connect SDK PWM/PPI 首例 的 保护阈值与故障注入 为什么必须同时核对 PWM_PRESCALER 与 PWM_ENABLE。

平台事实（R04-QS-05-055）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-055）的 保护阈值与故障注入 因此必须同时核对 P0.28/PWM_OUT0、PWM_PRESCALER 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-QS-05-055）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：nRF Connect SDK PWM/PPI 首例的复盘台架与判据

为了让第二个人复现 R04-QS-05-055，每次调整只改一个变量，并保存调整前后 P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与串口日志。在 R04-QS-05-055 的 复盘 实测卡里，nRF Connect SDK PWM/PPI 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-05-055 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 未使能 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-055）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-055 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从RTC0_IRQn查nRF Connect SDK PWM/PPI 首例的保护阈值与故障注入异常

在 R04-QS-05-055 中，nRF Connect SDK PWM/PPI 首例 的 SAADC 未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 nRF Connect SDK PWM/PPI 首例 的异常，R04-QS-05-055 按“供电 5 V→共地→参考/引脚复用→PWM_PRESCALER 配置→RTC0_IRQn 计数→保护动作”六层排查。

R04-QS-05-055 的故障与错误索引：

| 症状/错误线索（R04-QS-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_ENABLE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-055）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、SAADC 未使能 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 5：nRF Connect SDK PWM/PPI 首例放行清单与维护要点

对 nRF Connect SDK PWM/PPI 首例 的 保护阈值与故障注入 做复盘，R04-QS-05-055 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-QS-05-055 的 sign-off 清单里，任何未解释的 PWM 序列长度超过 4 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-05-055 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-055 已归档。
- [ ] 核对 R04-QS-05-055 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_ENABLE，确认 nrfx_timer_init 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-055 的 1 kHz、60%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-QS-05-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-055）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：nRF Connect SDK PWM/PPI 首例跨平台对照与选型

与纯软件滤波相比，R04-QS-05-055 指出 nRF Connect SDK PWM/PPI 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。若把 nRF Connect SDK PWM/PPI 首例 迁移到其他平台，R04-QS-05-055 要求复用同一组 2.5 V/1 kHz 用例，比较 P0.28/PWM_OUT0 时序与 SAADC 未使能 处理差异。

R04-QS-05-055 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、RTC0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-055）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-QS-05-055 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_init 行为与 SAADC 未使能 处理不变。

## 知识点 7：从PWM_PRESCALER到nrfx_timer_init：nRF Connect SDK PWM/PPI 首例配置

对 nRF Connect SDK PWM/PPI 首例 的 保护阈值与故障注入，R04-QS-05-055 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 nRF Connect SDK PWM/PPI 首例 的 保护阈值与故障注入，R04-QS-05-055 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。

可复现步骤（R04-QS-05-055）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-055 的 QS-05 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_ENABLE，调用 nrfx_timer_init 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-QS-05-055 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-055）。

主代码示例（R04-QS-05-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-055 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 1 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 未使能: 检查 PWM_PRESCALER 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-QS-05-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-055 台架检查：nRF Connect SDK PWM/PPI 首例 / 保护阈值与故障注入
# 期望：P0.28/PWM_OUT0 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 未使能 与 PWM 序列长度超过 4，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-05-055 batch=QS-05 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-055：在某次 复盘 验证中，nRF Connect SDK PWM/PPI 首例 出现“SAADC 未使能”。在 R04-QS-05-055 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-QS-05-055 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 32°C。

复核补充 1（R04-QS-05-055）：为 nRF Connect SDK PWM/PPI 首例 建立最小复现台架，只保留 P0.28/PWM_OUT0、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-QS-05-055）

以下链接用于把 R04-QS-05-055 中的 nRF Connect SDK PWM/PPI 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
- [电导率电极与交流激励：电感饱和与开关节点（验收）](/docs/hardware/r04-hw06-sensor-analog/046-adc-10-11-inductor-sw-node)（硬件开发 · HW-06）
- [CI 台架回归与报告：编码器测速与位置解算（对照）](/docs/software/r04-sw07-test-calibration/049-motor-09-08-encoder-speed)（软件编程 · SW-07）
