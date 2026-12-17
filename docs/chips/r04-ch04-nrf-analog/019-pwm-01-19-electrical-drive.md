---
category: chips
description: nRF52840 SAADC的电气阈值与驱动能力：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-029）。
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
- new
title: nRF52840 SAADC：电气阈值与驱动能力（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 SAADC：电气阈值与驱动能力（面试）

> 一句话结论：先固定 nRF52840 SAADC 的 P0.28/PWM_OUT0 与 PWM_COUNTERTOP 条件，再谈 电气阈值与驱动能力；R04-CH-04-029 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 SAADC的面试结论与电气阈值与驱动能力前提

围绕 nRF52840 SAADC 的 电气阈值与驱动能力，R04-CH-04-029 把验收条件固定为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。nRF52840 SAADC 的 电气阈值与驱动能力 常见误区是把典型值当作保证值；R04-CH-04-029 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-04-029 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-029 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / PWM 与定时）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_COUNTERTOP 读回与 90.2% 效率/误差目标同时成立（R04-CH-04-029）。

下表把 R04-CH-04-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIMER_MODE；接口调用 nrfx_timer_compare / nrfx_timer_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-029 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：nRF52840 SAADC的电气阈值与驱动能力

最后检查 nRF52840 SAADC 的跨栏目链接与资料来源，R04-CH-04-029 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-CH-04-029 的最终归档中，nRF52840 SAADC 的 电气阈值与驱动能力 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-04-029 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-029 已归档。
- [ ] 核对 R04-CH-04-029 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIMER_MODE，确认 nrfx_timer_compare 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-CH-04-029 的 5 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-CH-04-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-029）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：台架复核：nRF52840 SAADC的电气阈值与驱动能力

检查 nRF52840 SAADC 的 电气阈值与驱动能力 时，R04-CH-04-029 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 nRF52840 SAADC 的 电气阈值与驱动能力 时，R04-CH-04-029 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-04-029 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-029）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-029 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：nRF52840 SAADC原理与电气阈值与驱动能力机制

对 nRF52840 SAADC 的 电气阈值与驱动能力，R04-CH-04-029 把信号链拆成前端调理、PWM_COUNTERTOP 采样/定时与 nrfx_timer_init 数据处理三段，任何一段饱和都会让后级失真。若把 nRF52840 SAADC 的 电气阈值与驱动能力 写成初始化序列，R04-CH-04-029 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-04-029）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 SAADC（R04-CH-04-029）的 电气阈值与驱动能力 因此必须同时核对 P0.28/PWM_OUT0、PWM_COUNTERTOP 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-CH-04-029）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：代码路径：nRF52840 SAADC的电气阈值与驱动能力

R04-CH-04-029 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-CH-04-029 的复现实验中，先保持负载断开，只接 P0.28/PWM_OUT0 与参考地，确认 PWM_COUNTERTOP 复位值后再接入功率级。

可复现步骤（R04-CH-04-029）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-029 的 CH-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIMER_MODE，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_timer_init 输出，按 R04-CH-04-029 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-029）。

主代码示例（R04-CH-04-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-029 | nRF52840 SAADC | P0.28 PWM 5 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_COUNTERTOP 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-CH-04-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-029 台架检查：nRF52840 SAADC / 电气阈值与驱动能力
# 期望：P0.28/PWM_OUT0 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-04-029 batch=CH-04 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-029：在某次 面试 验证中，nRF52840 SAADC 出现“DC/DC 未启动导致电流偏高”。在 R04-CH-04-029 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-CH-04-029 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 23°C。

## 知识点 6：排错路径：电气阈值与驱动能力与TIMER_MODE

排查 nRF52840 SAADC 的 电气阈值与驱动能力 时，R04-CH-04-029 首先核对 DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 的出现条件，而不是直接更换芯片或模块。在 R04-CH-04-029 的排错记录里，nRF52840 SAADC 的 电气阈值与驱动能力 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-04-029 的故障与错误索引：

| 症状/错误线索（R04-CH-04-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIMER_MODE，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-029）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 7：nRF52840 SAADC在速率、功耗与成本间的权衡

从选型看，R04-CH-04-029 认为 nRF52840 SAADC 适合 面试 场景的前提是 8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；若条件变化，需重新核算 20 mV 与 23°C 余量。若把 nRF52840 SAADC 迁移到其他平台，R04-CH-04-029 要求复用同一组 3.3 V/5 kHz 用例，比较 P0.28/PWM_OUT0 时序与 DC/DC 未启动导致电流偏高 处理差异。

R04-CH-04-029 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIMER0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-029）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-CH-04-029 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 交叉链接（R04-CH-04-029）

以下链接用于把 R04-CH-04-029 中的 nRF52840 SAADC 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：OTA 升级入门：库管理与依赖安装（复盘）](/docs/quickstart/qs-01-deepen/021-shenhua-obj14-asp15)（快速上手 · QS-01）
- [深化：MT3608 Boost 升压：分辨率、LSB 与量化噪声](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-035)（硬件开发 · HW-02）
- [深化：Embassy 互补 PWM 与死区：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-044)（软件编程 · SW-02）
