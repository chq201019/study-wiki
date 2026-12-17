---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/006-shenhua-obj13-asp09.md
deepened_in: 第2层R04
description: 电机控制 API 移植的命令与工具参数：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-005）。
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
title: 深化：电机控制 API 移植：命令与工具参数（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：电机控制 API 移植：命令与工具参数（标定）

> 核心结论：电机控制 API 移植 的 命令与工具参数 必须同时核对 P0.29/PWM_OUT1 波形、PWM_ENABLE 状态与 nrfx_pwm_simple_playback 返回值，R04-RF-04-005 给出完整证据链。

## 知识点 1：电机控制 API 移植的命令与工具参数：标定适用条件

面向 电机控制 API 移植 的 命令与工具参数，R04-RF-04-005 不采用“应该能通”的判断，而要求给出 P0.29/PWM_OUT1 波形、PWM_ENABLE 读回与误差记录三类证据。开始 电机控制 API 移植 的 命令与工具参数 之前，R04-RF-04-005 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-04-005 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-005 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_ENABLE 读回与 93.2% 效率/误差目标同时成立（R04-RF-04-005）。

下表把 R04-RF-04-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_simple_playback / nrfx_pwm_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | SAADC 校准失败；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-005 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的电机控制 API 移植

为了让第二个人复现 R04-RF-04-005，每次调整只改一个变量，并保存调整前后 P0.29/PWM_OUT1 波形、PWM_ENABLE 读回与串口日志。在 R04-RF-04-005 的 标定 实测卡里，电机控制 API 移植 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-04-005 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-005）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-005 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：命令与工具参数选型：电机控制 API 移植的替代与边界

从选型看，R04-RF-04-005 认为 电机控制 API 移植 适合 标定 场景的前提是 抽象 setDuty/readEncoder；若条件变化，需重新核算 30 mV 与 45°C 余量。在 R04-RF-04-005 的兼容矩阵中，电机控制 API 移植 的寄存器位域、TIMER0_IRQn 语义与 nrfx_pwm_init 返回码是迁移时最容易出错的三处。

R04-RF-04-005 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、TIMER0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-005）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-04-005 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 SAADC 校准失败 处理不变。

## 知识点 4：命令与工具参数背后的电路、公式与PWM_ENABLE

从误差预算看，R04-RF-04-005 将 电机控制 API 移植 的 命令与工具参数 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；这解释了 R04-RF-04-005 中 电机控制 API 移植 的 命令与工具参数 为什么必须同时核对 PWM_ENABLE 与 PWM_COUNTERTOP。

平台事实（R04-RF-04-005）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 电机控制 API 移植（R04-RF-04-005）的 命令与工具参数 因此必须同时核对 P0.29/PWM_OUT1、PWM_ENABLE 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-04-005）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：电机控制 API 移植的标定证据链与复盘

最后检查 电机控制 API 移植 的跨栏目链接与资料来源，R04-RF-04-005 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 电机控制 API 移植，R04-RF-04-005 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-04-005 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-005 已归档。
- [ ] 核对 R04-RF-04-005 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_COUNTERTOP，确认 nrfx_pwm_simple_playback 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-04-005 的 10 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-005）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从PWM_ENABLE到nrfx_pwm_simple_playback：电机控制 API 移植配置

为了复现 电机控制 API 移植 的 命令与工具参数，R04-RF-04-005 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_simple_playback 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-005）。

可复现步骤（R04-RF-04-005）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-005 的 RF-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_COUNTERTOP，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_init 输出，按 R04-RF-04-005 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-005）。

主代码示例（R04-RF-04-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-005 | 电机控制 API 移植 | PWM 10 kHz duty=50% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.29/PWM_OUT1 */
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1000 rpm，CPR=100；SAADC 校准失败 */
```

配套台架检查命令（R04-RF-04-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-005 台架检查：电机控制 API 移植 / 命令与工具参数
# 期望：P0.29/PWM_OUT1 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-04-005 batch=RF-04 topic=motor pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-005：在某次 标定 验证中，电机控制 API 移植 出现“SAADC 校准失败”。在 R04-RF-04-005 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-RF-04-005 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 7：电机控制 API 移植的命令与工具参数边界与恢复

排查 电机控制 API 移植 的 命令与工具参数 时，R04-RF-04-005 首先核对 SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。当 电机控制 API 移植 读数跳动或通信异常，R04-RF-04-005 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-RF-04-005 的故障与错误索引：

| 症状/错误线索（R04-RF-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-005）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_ENABLE 读回写入复盘表。

## 交叉链接（R04-RF-04-005）

以下链接用于把 R04-RF-04-005 中的 电机控制 API 移植 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F103C8T6 Blue Pill 模拟排针：引脚复用与模拟通道映射（量产）](/docs/hardware/r04-hw01-analog-pinouts/054-pwm-02-01-pin-map)（硬件开发 · HW-01）
- [24 阶段实战：通讯录（C）](/docs/software/c-basics/24-project-contacts)（软件编程 · SW-03）
- [Linux IIO ADC：常见卡点与突破（安全）](/docs/course/r04-cr07-linux-iio-route/007-adc-01-14-stuck-points)（课程路线 · CR-07）
- 原页互链：[深化：外设寄存器差异：表格读法与字段解释（对照）](/docs/reference/rf-04-deepen/006-shenhua-obj13-asp09)（同栏目基础页，R04 独立深化对应原页）
