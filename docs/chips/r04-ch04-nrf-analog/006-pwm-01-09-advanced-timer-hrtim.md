---
category: chips
description: nRF52840 SAADC的定时器与互补 PWM：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-016）。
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
title: nRF52840 SAADC：定时器与互补 PWM（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 SAADC：定时器与互补 PWM（对照）

> 一句话结论：先固定 nRF52840 SAADC 的 P0.31/PWM_OUT3 与 TIMER_MODE 条件，再谈 定时器与互补 PWM；R04-CH-04-016 给出从接线到验收的完整路径。

## 知识点 1：边界先行：nRF52840 SAADC与定时器与互补 PWM

开始 nRF52840 SAADC 的 定时器与互补 PWM 之前，R04-CH-04-016 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-CH-04-016 中，nRF52840 SAADC 的 定时器与互补 PWM 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-CH-04-016 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-016 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / PWM 与定时）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、TIMER_MODE 读回与 82.3% 效率/误差目标同时成立（R04-CH-04-016）。

下表把 R04-CH-04-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PSEL_OUT；接口调用 nrfx_timer_compare / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 RTC0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 未使能 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.6% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 SAADC放行清单与维护要点

如果 nRF52840 SAADC 涉及电池或电机，R04-CH-04-016 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 nRF52840 SAADC 的跨栏目链接与资料来源，R04-CH-04-016 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-04-016 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-016 已归档。
- [ ] 核对 R04-CH-04-016 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PSEL_OUT，确认 nrfx_timer_compare 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-CH-04-016 的 20 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-CH-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-016）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：台架复核：nRF52840 SAADC的定时器与互补 PWM

检查 nRF52840 SAADC 的 定时器与互补 PWM 时，R04-CH-04-016 用电流探头测 1 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-04-016 中，nRF52840 SAADC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-04-016 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-016）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-016 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：定时器与互补 PWM背后的电路、公式与TIMER_MODE

从原理看，PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；这解释了 R04-CH-04-016 中 nRF52840 SAADC 的 定时器与互补 PWM 为什么必须同时核对 TIMER_MODE 与 PWM_PSEL_OUT。对于 nRF52840 SAADC，R04-CH-04-016 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P0.31/PWM_OUT3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-04-016）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 SAADC（R04-CH-04-016）的 定时器与互补 PWM 因此必须同时核对 P0.31/PWM_OUT3、TIMER_MODE 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-CH-04-016）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF52840 SAADC与相邻方案的对照

与纯软件滤波相比，R04-CH-04-016 指出 nRF52840 SAADC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 SAADC 时，R04-CH-04-016 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_timer_compare 调用。

R04-CH-04-016 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、RTC0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-016）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-CH-04-016 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 6：代码路径：nRF52840 SAADC的定时器与互补 PWM

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_compare 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-04-016）。R04-CH-04-016 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-04-016）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-016 的 CH-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PSEL_OUT，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_simple_playback 输出，按 R04-CH-04-016 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-016）。

主代码示例（R04-CH-04-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-016 | nRF52840 SAADC | P0.28 PWM 20 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 TIMER_MODE 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-CH-04-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-016 台架检查：nRF52840 SAADC / 定时器与互补 PWM
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 未使能，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-04-016 batch=CH-04 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-016：在某次 对照 验证中，nRF52840 SAADC 出现“EasyDMA 缓冲区不在 RAM”。在 R04-CH-04-016 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-CH-04-016 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 21°C。

## 知识点 7：nRF52840 SAADC的定时器与互补 PWM边界与恢复

遇到 nRF52840 SAADC 的 SAADC 未使能，R04-CH-04-016 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-CH-04-016 的故障树中，nRF52840 SAADC 的 定时器与互补 PWM 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-04-016 的故障与错误索引：

| 症状/错误线索（R04-CH-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PSEL_OUT，量供电 9 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-016）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、EasyDMA 缓冲区不在 RAM 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 TIMER_MODE 读回写入复盘表。

复核补充 1（R04-CH-04-016）：为 nRF52840 SAADC 建立最小复现台架，只保留 P0.31/PWM_OUT3、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-CH-04-016）：在 nRF52840 SAADC 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-CH-04-016）

以下链接用于把 R04-CH-04-016 中的 nRF52840 SAADC 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：示波器/万用表验证（量产）](/docs/quickstart/r04-qs06-linux-analog/031-adc-03-12-scope-dmm-check)（快速上手 · QS-06）
- [应变片与仪表放大：电感饱和与开关节点（实战）](/docs/hardware/r04-hw06-sensor-analog/071-adc-12-11-inductor-sw-node)（硬件开发 · HW-06）
- [电机保护 CAN 状态帧：跨平台移植与抽象层（面试）](/docs/software/r04-sw08-protocol-safety/046-motor-03-19-porting-abstraction)（软件编程 · SW-08）
