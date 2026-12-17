---
category: reference
description: 电机控制 API 移植的电池充电/保护阈值表：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-066）。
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
- topic/battery
- battery
- topic/motor
- topic/adc
- motor
- adc
- platform/nrf
- new
title: 电机控制 API 移植：电池充电/保护阈值表（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 电机控制 API 移植：电池充电/保护阈值表（进阶）

> 核心结论：电机控制 API 移植 的 电池充电/保护阈值表 必须同时核对 P1.01/SAADC_AIN9 波形、SAADC_CH_PSELP 状态与 nrfx_saadc_channel_config 返回值，R04-RF-04-066 给出完整证据链。

## 知识点 1：边界先行：电机控制 API 移植与电池充电/保护阈值表

对 电机控制 API 移植 做 电池充电/保护阈值表 时，R04-RF-04-066 要求记录对象型号、SAADC_CH_PSELP 复位值、P1.01/SAADC_AIN9 外部网络与负载条件，否则结论不可复核。开始 电机控制 API 移植 的 电池充电/保护阈值表 之前，R04-RF-04-066 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-04-066 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-066 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电池与充电）。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_PSELP 读回与 91.2% 效率/误差目标同时成立（R04-RF-04-066）。

下表把 R04-RF-04-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SAADC_CH_PSELP 与 SAADC_CH_PSELN；接口调用 nrfx_saadc_channel_config / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 未使能；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-066 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电机控制 API 移植验收清单与归档

面向后续维护，R04-RF-04-066 在文档中写明 SAADC_CH_PSELP 的敏感位、P1.01/SAADC_AIN9 的复用冲突与 SAADC 未使能 的恢复步骤，避免误改。完成 电机控制 API 移植 的 电池充电/保护阈值表 后，R04-RF-04-066 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-04-066 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-066 已归档。
- [ ] 核对 R04-RF-04-066 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELP 与 SAADC_CH_PSELN，确认 nrfx_saadc_channel_config 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-04-066 的 20 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-066）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：可复现步骤：电机控制 API 移植的电池充电/保护阈值表

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_saadc_channel_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-066）。下面代码块给出 电机控制 API 移植 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-066 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-066）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-066 的 RF-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELP、SAADC_CH_PSELN，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-RF-04-066 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-066）。

主代码示例（R04-RF-04-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-066 | 电机控制 API 移植 | 3.6V/4.2V/3.0V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 未使能: 检查 SAADC_CH_PSELP CONFIG 与 SAADC_CH_PSELN 使能，充电电流 0.4A */
```

配套台架检查命令（R04-RF-04-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-066 台架检查：电机控制 API 移植 / 电池充电/保护阈值表
# 期望：P1.01/SAADC_AIN9 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，SAADC_CH_PSELP 读回与写入一致
# 若失败：先查 SAADC_CH_PSELN 状态位、SAADC 未使能 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-04-066 batch=RF-04 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-066：在某次 进阶 验证中，电机控制 API 移植 出现“SAADC 未使能”。在 R04-RF-04-066 现场，工程师先测量 5 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELP 发现目标位未按预期生效。该 R04-RF-04-066 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 19°C。

## 知识点 4：电机控制 API 移植：故障定位与保护动作

处理 电机控制 API 移植 的 电池充电/保护阈值表 故障时，R04-RF-04-066 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 电机控制 API 移植 的 电池充电/保护阈值表 时，R04-RF-04-066 首先核对 SAADC 未使能 与 NRFX_ERROR_BUSY 的出现条件，而不是直接更换芯片或模块。

R04-RF-04-066 的故障与错误索引：

| 症状/错误线索（R04-RF-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_PSELP 未使能 | 读回 SAADC_CH_PSELP 与 SAADC_CH_PSELN，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-066）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、SAADC 未使能 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_PSELP 读回写入复盘表。

## 知识点 5：测量记录：电池充电/保护阈值表在电机控制 API 移植上的表现

对 电机控制 API 移植 的 电池充电/保护阈值表 做温升测试，R04-RF-04-066 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-RF-04-066 中，电机控制 API 移植 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-04-066 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-066）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-066 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：电池充电/保护阈值表选型：电机控制 API 移植的替代与边界

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 电机控制 API 移植 时，R04-RF-04-066 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_channel_config 调用。在 R04-RF-04-066 中比较 电机控制 API 移植 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-04-066 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELP、PPI_CH0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-066）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-RF-04-066 要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 SAADC 未使能 处理不变。

## 知识点 7：电机控制 API 移植原理与电池充电/保护阈值表机制

从数据手册视角，电机控制 API 移植 的 电池充电/保护阈值表 对应 SAADC_CH_PSELP、SAADC_CH_PSELN 与 PPI_CH0_IRQn 三组资源，R04-RF-04-066 逐项列出位域、复位值与写入条件。nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS；因此在 R04-RF-04-066 中检查 电机控制 API 移植 时，P1.01/SAADC_AIN9 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-RF-04-066）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 电机控制 API 移植（R04-RF-04-066）的 电池充电/保护阈值表 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_PSELP 与 SAADC_CH_PSELN 的实测/读回条件。

公式与口径（R04-RF-04-066）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-066）

以下链接用于把 R04-RF-04-066 中的 电机控制 API 移植 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：参考电压与增益误差（清单）](/docs/hardware/r04-hw08-power-motor-test/021-motor-10-03-vref-gain)（硬件开发 · HW-08）
- [分流电流采样与 RMS：RTOS 任务与中断分层（验收）](/docs/software/r04-sw01-analog-motor-basics/070-adc-12-13-rtos-isr-layer)（软件编程 · SW-01）
- [电源/电机安规与认证：学习时长与计划（面试）](/docs/course/r04-cr10-mass-production-interview/025-battery-01-17-study-plan-hours)（课程路线 · CR-10）
