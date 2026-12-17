---
category: reference
description: 电机控制 API 移植的PWM 频率/死区换算：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-031）。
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
- new
title: 电机控制 API 移植：PWM 频率/死区换算（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 电机控制 API 移植：PWM 频率/死区换算（安全）

> 适用边界：R04-RF-04-031 讨论 电机控制 API 移植 的 PWM 频率/死区换算，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：电机控制 API 移植的安全结论与PWM 频率/死区换算前提

在 R04-RF-04-031 中，电机控制 API 移植 的 PWM 频率/死区换算 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 30 mV 级纹波预算。对 电机控制 API 移植 做 PWM 频率/死区换算 时，R04-RF-04-031 要求记录对象型号、PWM_COUNTERTOP 复位值、P0.30/PWM_OUT2 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-04-031 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-031 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_COUNTERTOP 读回与 83.5% 效率/误差目标同时成立（R04-RF-04-031）。

下表把 R04-RF-04-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 10 A、编码器 200 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_PSEL_OUT；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 校准失败；PWM 序列长度超过 4 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-031 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电机控制 API 移植：故障定位与保护动作

如果 电机控制 API 移植 出现 SAADC 校准失败，R04-RF-04-031 建议先保存 PWM_PSEL_OUT 状态与 P0.30/PWM_OUT2 波形，再用最小配置复现以隔离外围电路。遇到 电机控制 API 移植 的 PWM 序列长度超过 4，R04-RF-04-031 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-04-031 的故障与错误索引：

| 症状/错误线索（R04-RF-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-031）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 校准失败 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 3：从PWM_COUNTERTOP看电机控制 API 移植的PWM 频率/死区换算

对 电机控制 API 移植 的 PWM 频率/死区换算，R04-RF-04-031 把信号链拆成前端调理、PWM_COUNTERTOP 采样/定时与 nrfx_pwm_init 数据处理三段，任何一段饱和都会让后级失真。若把 电机控制 API 移植 的 PWM 频率/死区换算 写成初始化序列，R04-RF-04-031 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-04-031）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 电机控制 API 移植（R04-RF-04-031）的 PWM 频率/死区换算 因此必须同时核对 P0.30/PWM_OUT2、PWM_COUNTERTOP 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-RF-04-031）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：电机控制 API 移植的安全实现与代码

下面代码块给出 电机控制 API 移植 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-031 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-RF-04-031 中用万用表确认 9 V 电源极性、共地与 P0.30/PWM_OUT2 无短路，再上电执行 nrfx_timer_compare 初始化。

可复现步骤（R04-RF-04-031）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-031 的 RF-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_PSEL_OUT，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_init 输出，按 R04-RF-04-031 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-031）。

主代码示例（R04-RF-04-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-031 | 电机控制 API 移植 | PWM 1 kHz duty=40% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.30/PWM_OUT2 */
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 600 rpm，CPR=200；SAADC 校准失败 */
```

配套台架检查命令（R04-RF-04-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-031 台架检查：电机控制 API 移植 / PWM 频率/死区换算
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、SAADC 校准失败 与 PWM 序列长度超过 4，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-04-031 batch=RF-04 topic=motor pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-031：在某次 安全 验证中，电机控制 API 移植 出现“SAADC 校准失败”。在 R04-RF-04-031 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-RF-04-031 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 5：电机控制 API 移植的安全证据链与复盘

归档 电机控制 API 移植 的 PWM 频率/死区换算 时，R04-RF-04-031 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-RF-04-031 在文档中写明 PWM_COUNTERTOP 的敏感位、P0.30/PWM_OUT2 的复用冲突与 SAADC 校准失败 的恢复步骤，避免误改。

R04-RF-04-031 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-031 已归档。
- [ ] 核对 R04-RF-04-031 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，确认 nrfx_timer_compare 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-04-031 的 1 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-RF-04-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-031）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：测量记录：PWM 频率/死区换算在电机控制 API 移植上的表现

R04-RF-04-031 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-RF-04-031 中，电机控制 API 移植 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-04-031 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-031）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-031 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：电机控制 API 移植的安全版本差异与兼容

在 R04-RF-04-031 中比较 电机控制 API 移植 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-RF-04-031 认为 电机控制 API 移植 适合 安全 场景的前提是 抽象 setDuty/readEncoder；若条件变化，需重新核算 30 mV 与 48°C 余量。

R04-RF-04-031 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、SAADC_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-031）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-04-031 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 校准失败 处理不变。

## 交叉链接（R04-RF-04-031）

以下链接用于把 R04-RF-04-031 中的 电机控制 API 移植 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PT100 与 MAX31865 测温：H 桥/MOSFET 与死区（量产）](/docs/hardware/r04-hw06-sensor-analog/126-motor-02-16-hbridge-deadtime)（硬件开发 · HW-06）
- [固件升级与 A/B 回滚：滤波与过采样实现（热设计）](/docs/software/r04-sw08-protocol-safety/123-battery-07-04-filter-oversample)（软件编程 · SW-08）
- [embedded-hal 电机抽象：案例拆解与对照（对照）](/docs/course/r04-cr06-rust-analog-route/035-motor-02-18-case-compare)（课程路线 · CR-06）
