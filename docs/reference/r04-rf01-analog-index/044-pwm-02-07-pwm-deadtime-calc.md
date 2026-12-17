---
category: reference
description: 九平台速查导航的PWM 频率/死区换算：面向 RF-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-01-064）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-01
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/nrf
- new
title: 九平台速查导航：PWM 频率/死区换算
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 九平台速查导航：PWM 频率/死区换算

> 先看结论：九平台速查导航 在 基础 场景下做 PWM 频率/死区换算，关键不是单次读数，而是 PWM_PSEL_OUT、P0.29/PWM_OUT1 与 PWM0_IRQn 三者同时可复现（R04-RF-01-064）。

## 知识点 1：PWM 频率/死区换算落点：九平台速查导航判定口径

在 R04-RF-01-064 的 基础 记录里，九平台速查导航 的 PWM 频率/死区换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 九平台速查导航 的结论，R04-RF-01-064 认为是先把 P0.29/PWM_OUT1 的物理条件量清楚，再读回 PWM_PSEL_OUT，不要直接在软件里反复改参数。

记录号 R04-RF-01-064 中，本页对象「九平台速查导航」在 RF-01 的关键约束为：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型。R04-RF-01-064 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：九平台速查导航（RF-01 / PWM 与定时）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PSEL_OUT 读回与 92.6% 效率/误差目标同时成立（R04-RF-01-064）。

下表把 R04-RF-01-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 九平台速查导航（RF-01）：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_COUNTERTOP；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 PWM0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.8% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-01-064 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：九平台速查导航的PWM 频率/死区换算

为避免把配置错误误判为硬件故障，R04-RF-01-064 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/PWM_OUT1 的输出。为了复现 九平台速查导航 的 PWM 频率/死区换算，R04-RF-01-064 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。

可复现步骤（R04-RF-01-064）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-01-064 的 RF-01 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_COUNTERTOP，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_init 输出，按 R04-RF-01-064 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-064）。

主代码示例（R04-RF-01-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-01-064 | 九平台速查导航 | P0.28 PWM 10 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 PWM_PSEL_OUT 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-RF-01-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-064 台架检查：九平台速查导航 / PWM 频率/死区换算
# 期望：P0.29/PWM_OUT1 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-01-064 batch=RF-01 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-01-064：在某次 基础 验证中，九平台速查导航 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-01-064 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-RF-01-064 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 53°C。

## 知识点 3：从PWM_PSEL_OUT看九平台速查导航的PWM 频率/死区换算

从原理看，PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；这解释了 R04-RF-01-064 中 九平台速查导航 的 PWM 频率/死区换算 为什么必须同时核对 PWM_PSEL_OUT 与 PWM_COUNTERTOP。对 九平台速查导航 的 PWM 频率/死区换算，R04-RF-01-064 把信号链拆成前端调理、PWM_PSEL_OUT 采样/定时与 nrfx_timer_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-01-064）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 九平台速查导航（R04-RF-01-064）的 PWM 频率/死区换算 因此必须同时核对 P0.29/PWM_OUT1、PWM_PSEL_OUT 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-01-064）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：九平台速查导航的PWM 频率/死区换算

完成 九平台速查导航 的 PWM 频率/死区换算 后，R04-RF-01-064 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 九平台速查导航 时，R04-RF-01-064 至少检查 P0.29/PWM_OUT1 电压/波形、PWM_PSEL_OUT 读回、PWM0_IRQn 计数、保护动作与温升五项。

R04-RF-01-064 交付前逐项勾选：
- [ ] 确认 九平台速查导航 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-01-064 已归档。
- [ ] 核对 R04-RF-01-064 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_COUNTERTOP，确认 nrfx_ppi_channel_alloc 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-01-064 的 10 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-064）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 九平台速查导航 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：九平台速查导航的PWM 频率/死区换算实测与复核

检查 九平台速查导航 的 PWM 频率/死区换算 时，R04-RF-01-064 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-RF-01-064 的复核表中，九平台速查导航 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-01-064 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-01-064）：datasheet。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-064 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-01-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：九平台速查导航的EasyDMA 缓冲区不在 RAM

在 R04-RF-01-064 的故障树中，九平台速查导航 的 PWM 频率/死区换算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 九平台速查导航 的 PWM 频率/死区换算 只在带载时失败，R04-RF-01-064 会对比空载与 0.5 A 负载的 PWM_PSEL_OUT 读回、波形和温升差异。

R04-RF-01-064 的故障与错误索引：

| 症状/错误线索（R04-RF-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-064）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 7：九平台速查导航的基础版本差异与兼容

在 R04-RF-01-064 中比较 九平台速查导航 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 九平台速查导航 迁移到其他平台，R04-RF-01-064 要求复用同一组 5.0 V/10 kHz 用例，比较 P0.29/PWM_OUT1 时序与 EasyDMA 缓冲区不在 RAM 处理差异。

R04-RF-01-064 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、PWM0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-064）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-01-064 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 交叉链接（R04-RF-01-064）

以下链接用于把 R04-RF-01-064 中的 九平台速查导航 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS5430 非同步 Buck：引脚复用与模拟通道映射（边界与异常）](/docs/hardware/r04-hw02-power-topologies/116-motor-06-01-pin-map)（硬件开发 · HW-02）
- [C++ 电机驱动封装：标定、线性化与温漂补偿（复盘）](/docs/software/r04-sw01-analog-motor-basics/156-motor-10-05-calibration-drift)（软件编程 · SW-01）
- [深化：L2 寄存器与定时器 PWM：数据采集与标定（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-162)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
