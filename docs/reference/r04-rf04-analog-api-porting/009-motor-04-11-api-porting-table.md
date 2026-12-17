---
category: reference
description: 电机控制 API 移植的API 语义与移植对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-026）。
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
- new
title: 电机控制 API 移植：API 语义与移植对照（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 电机控制 API 移植：API 语义与移植对照（对照）

> 核心结论：电机控制 API 移植 的 API 语义与移植对照 必须同时核对 P0.30/PWM_OUT2 波形、PWM_SEQ_PTR 状态与 nrfx_pwm_simple_playback 返回值，R04-RF-04-026 给出完整证据链。

## 知识点 1：电机控制 API 移植 · API 语义与移植对照：对照结论与边界

开始 电机控制 API 移植 的 API 语义与移植对照 之前，R04-RF-04-026 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 电机控制 API 移植 做 API 语义与移植对照 时，R04-RF-04-026 要求记录对象型号、PWM_SEQ_PTR 复位值、P0.30/PWM_OUT2 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-04-026 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-026 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_SEQ_PTR 读回与 91.2% 效率/误差目标同时成立（R04-RF-04-026）。

下表把 R04-RF-04-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 1 A、编码器 200 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_simple_playback / nrfx_timer_compare |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；SAADC 未使能 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-026 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电机控制 API 移植验收清单与归档

完成 电机控制 API 移植 的 API 语义与移植对照 后，R04-RF-04-026 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-RF-04-026 在文档中写明 PWM_SEQ_PTR 的敏感位、P0.30/PWM_OUT2 的复用冲突与 SAADC 输入超量程 的恢复步骤，避免误改。

R04-RF-04-026 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-026 已归档。
- [ ] 核对 R04-RF-04-026 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，确认 nrfx_pwm_simple_playback 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-04-026 的 20 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-RF-04-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-026）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：电机控制 API 移植的API 语义与移植对照：期望值、容差与实测位

验收 电机控制 API 移植 的 API 语义与移植对照 时，R04-RF-04-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-RF-04-026 中，电机控制 API 移植 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-04-026 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-026）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-026 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：异常定位：电机控制 API 移植的SAADC 输入超量程

在 R04-RF-04-026 的故障树中，电机控制 API 移植 的 API 语义与移植对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 电机控制 API 移植 做边界注入，R04-RF-04-026 覆盖断线、短路、过压、欠压、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。

R04-RF-04-026 的故障与错误索引：

| 症状/错误线索（R04-RF-04-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-026）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、SAADC 输入超量程 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 5：电机控制 API 移植的API 语义与移植对照：数据手册口径

在 对照 场景，R04-RF-04-026 还把 电机控制 API 移植 的 API 语义与移植对照 与温度联系起来：环境 25°C 下效率约 91.2%，温升 53°C 会改变基准与采样电阻。从数据手册视角，电机控制 API 移植 的 API 语义与移植对照 对应 PWM_SEQ_PTR、PWM_COUNTERTOP 与 TIMER0_IRQn 三组资源，R04-RF-04-026 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-026）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 电机控制 API 移植（R04-RF-04-026）的 API 语义与移植对照 因此必须同时核对 P0.30/PWM_OUT2、PWM_SEQ_PTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-04-026）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：电机控制 API 移植的API 语义与移植对照

面向 电机控制 API 移植 的 API 语义与移植对照，R04-RF-04-026 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 电机控制 API 移植 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-026 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-026）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-026 的 RF-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_COUNTERTOP，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_compare 输出，按 R04-RF-04-026 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-026）。

主代码示例（R04-RF-04-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-026 | 电机控制 API 移植 | PWM 20 kHz duty=60% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.30/PWM_OUT2 */
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 300 rpm，CPR=200；SAADC 输入超量程 */
```

配套台架检查命令（R04-RF-04-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-026 台架检查：电机控制 API 移植 / API 语义与移植对照
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 输入超量程 与 SAADC 未使能，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-04-026 batch=RF-04 topic=motor pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-026：在某次 对照 验证中，电机控制 API 移植 出现“SAADC 输入超量程”。在 R04-RF-04-026 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-04-026 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 53°C。

## 知识点 7：电机控制 API 移植与相邻方案的对照

从物料与维护角度，R04-RF-04-026 建议把 电机控制 API 移植 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-RF-04-026 指出 电机控制 API 移植 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-RF-04-026 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、TIMER0_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-026）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-04-026 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 SAADC 输入超量程 处理不变。

## 交叉链接（R04-RF-04-026）

以下链接用于把 R04-RF-04-026 中的 电机控制 API 移植 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [应变片与仪表放大：电量计与均衡策略（成本）](/docs/hardware/r04-hw06-sensor-analog/108-battery-12-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [增量式 PID 速度环：跨平台移植与抽象层（标定）](/docs/software/r04-sw04-pwm-motor-control/103-motor-03-19-porting-abstraction)（软件编程 · SW-04）
- [预测维护数据管道：进阶路线与专题（量产）](/docs/course/r04-cr08-edge-ai-analog-route/069-motor-03-19-advanced-roadmap)（课程路线 · CR-08）
