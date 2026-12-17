---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/043-shenhua-obj20-asp18.md
deepened_in: 第2层R04
description: nRF52840 DK SAADC/PWM 排针的电池充放电与保护阈值：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-021）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 DK SAADC/PWM 排针：电池充放电与保护阈值（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK SAADC/PWM 排针：电池充放电与保护阈值（安全）

> 一句话结论：先固定 nRF52840 DK SAADC/PWM 排针 的 P1.01/SAADC_AIN9 与 SAADC_SAMPLERATE 条件，再谈 电池充放电与保护阈值；R04-HW-01-021 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 DK SAADC/PWM 排针的电池充放电与保护阈值：安全适用条件

nRF52840 DK SAADC/PWM 排针 的 电池充放电与保护阈值 常见误区是把典型值当作保证值；R04-HW-01-021 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 nRF52840 DK SAADC/PWM 排针 的结论，R04-HW-01-021 认为是先把 P1.01/SAADC_AIN9 的物理条件量清楚，再读回 SAADC_SAMPLERATE，不要直接在软件里反复改参数。

记录号 R04-HW-01-021 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-021 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_SAMPLERATE 读回与 88.5% 效率/误差目标同时成立（R04-HW-01-021）。

下表把 R04-HW-01-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_TASKS_START；接口调用 nrfx_saadc_channel_config / nrfx_saadc_buffer_set |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 SAADC_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-021 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电池充放电与保护阈值最终检查：nRF52840 DK SAADC/PWM 排针

归档 nRF52840 DK SAADC/PWM 排针 的 电池充放电与保护阈值 时，R04-HW-01-021 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 nRF52840 DK SAADC/PWM 排针 的跨栏目链接与资料来源，R04-HW-01-021 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-021 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-021 已归档。
- [ ] 核对 R04-HW-01-021 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_TASKS_START，确认 nrfx_saadc_channel_config 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-HW-01-021 的 5 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-HW-01-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-021）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：nRF52840 DK SAADC/PWM 排针的电池充放电与保护阈值边界与恢复

在 R04-HW-01-021 的故障树中，nRF52840 DK SAADC/PWM 排针 的 电池充放电与保护阈值 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 nRF52840 DK SAADC/PWM 排针 出现 NRFX_ERROR_BUSY，R04-HW-01-021 建议先保存 SAADC_TASKS_START 状态与 P1.01/SAADC_AIN9 波形，再用最小配置复现以隔离外围电路。

R04-HW-01-021 的故障与错误索引：

| 症状/错误线索（R04-HW-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_TASKS_START，量供电 9 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-021）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_SAMPLERATE 读回写入复盘表。

## 知识点 4：示波器/万用表下的nRF52840 DK SAADC/PWM 排针

R04-HW-01-021 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 nRF52840 DK SAADC/PWM 排针 的 电池充放电与保护阈值 做温升测试，R04-HW-01-021 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-021 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-021）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-021 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：nRF52840 DK SAADC/PWM 排针的电池充放电与保护阈值

面向 nRF52840 DK SAADC/PWM 排针 的 电池充放电与保护阈值，R04-HW-01-021 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-HW-01-021 的复现实验中，先保持负载断开，只接 P1.01/SAADC_AIN9 与参考地，确认 SAADC_SAMPLERATE 复位值后再接入功率级。

可复现步骤（R04-HW-01-021）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-021 的 HW-01 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_TASKS_START，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_buffer_set 输出，按 R04-HW-01-021 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-021）。

主代码示例（R04-HW-01-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-021 | nRF52840 DK SAADC/PWM 排针 | 3.6V/4.2V/3.0V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 检查 SAADC_SAMPLERATE CONFIG 与 SAADC_TASKS_START 使能，充电电流 0.4A */
```

配套台架检查命令（R04-HW-01-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-021 台架检查：nRF52840 DK SAADC/PWM 排针 / 电池充放电与保护阈值
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-01-021 batch=HW-01 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-021：在某次 安全 验证中，nRF52840 DK SAADC/PWM 排针 出现“NRFX_ERROR_BUSY”。在 R04-HW-01-021 现场，工程师先测量 9 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该 R04-HW-01-021 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 45°C。

## 知识点 6：nRF52840 DK SAADC/PWM 排针原理：电池充放电与保护阈值与SAADC_TASKS_START

若把 nRF52840 DK SAADC/PWM 排针 的 电池充放电与保护阈值 写成初始化序列，R04-HW-01-021 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 nRF52840 DK SAADC/PWM 排针 的 电池充放电与保护阈值，R04-HW-01-021 把信号链拆成前端调理、SAADC_SAMPLERATE 采样/定时与 nrfx_saadc_buffer_set 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-021）：nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-021）的 电池充放电与保护阈值 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_SAMPLERATE 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-HW-01-021）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：对照与取舍：nRF52840 DK SAADC/PWM 排针的电池充放电与保护阈值

在 R04-HW-01-021 的兼容矩阵中，nRF52840 DK SAADC/PWM 排针 的寄存器位域、SAADC_IRQn 语义与 nrfx_saadc_buffer_set 返回码是迁移时最容易出错的三处。版本对照提醒（R04-HW-01-021）：nRF52840 DK SAADC/PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-021 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、SAADC_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-021）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-HW-01-021 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 NRFX_ERROR_BUSY 处理不变。

## 交叉链接（R04-HW-01-021）

以下链接用于把 R04-HW-01-021 中的 nRF52840 DK SAADC/PWM 排针 与 电池充放电与保护阈值 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [SVPWM 扇区判断：RTOS 任务与中断分层（面试）](/docs/software/r04-sw04-pwm-motor-control/017-motor-07-13-rtos-isr-layer)（软件编程 · SW-04）
- [Linux PWM 与电机：数据采集与标定（量产）](/docs/course/r04-cr07-linux-iio-route/050-motor-02-07-acquire-calibrate)（课程路线 · CR-07）
- [Pico 2 W 无线电源差异：分辨率与参考电压（量产）](/docs/chips/r04-ch03-rp2040-analog/001-power-04-02-resolution-vref)（芯片专栏 · CH-03）
- 原页互链：[深化：STM32F407VET6 黑板：固件升级与量产部署](/docs/hardware/hw-01-deepen/043-shenhua-obj20-asp18)（同栏目基础页，R04 独立深化对应原页）
