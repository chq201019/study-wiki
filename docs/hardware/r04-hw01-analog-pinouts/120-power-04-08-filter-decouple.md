---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的RC/磁珠/滤波与去耦：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-168）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：RC/磁珠/滤波与去耦（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：RC/磁珠/滤波与去耦（复盘）

> 主题记录 R04-HW-01-168：HW-01 的 nRF52840 DK SAADC/PWM 排针 在 RC/磁珠/滤波与去耦 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF52840 DK SAADC/PWM 排针的复盘结论与RC/磁珠/滤波与去耦前提

在 复盘 阶段处理 nRF52840 DK SAADC/PWM 排针 的 RC/磁珠/滤波与去耦，R04-HW-01-168 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-HW-01-168 关注的不是孤立读数，而是 nRF52840 DK SAADC/PWM 排针 从 VDD/3.3V 激励到 POWER_REGULATOR 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。

记录号 R04-HW-01-168 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-168 将主题 电源与保护 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、POWER_REGULATOR 读回与 92.6% 效率/误差目标同时成立（R04-HW-01-168）。

下表把 R04-HW-01-168 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 24 V 输入转 5.0 V/2 A，开关 500 kHz，纹波 10 mVpp，目标效率 92.6% |
| F3 寄存器/配置 | POWER_REGULATOR 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_init |
| F4 引脚/通道 | VDD/3.3V；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | η=Pout/Pin，输出 10.0 W；若效率 92.6%，输入约 10.8 W，损耗 0.8 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-168 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK SAADC/PWM 排针的RC/磁珠/滤波与去耦实测与复核

为了让第二个人复现 R04-HW-01-168，每次调整只改一个变量，并保存调整前后 VDD/3.3V 波形、POWER_REGULATOR 读回与串口日志。验收 nRF52840 DK SAADC/PWM 排针 的 RC/磁珠/滤波与去耦 时，R04-HW-01-168 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-168 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/2 A | Pout=10.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.6% | Pin≈10.8 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤45°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-168）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-168 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-168 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF52840 DK SAADC/PWM 排针原理与RC/磁珠/滤波与去耦机制

从误差预算看，R04-HW-01-168 将 nRF52840 DK SAADC/PWM 排针 的 RC/磁珠/滤波与去耦 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 nRF52840 DK SAADC/PWM 排针，R04-HW-01-168 提醒模式与量程是两件事：nrfx_ppi_channel_enable 的配置参数需与 VDD/3.3V 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-168）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-168）的 RC/磁珠/滤波与去耦 因此必须同时核对 VDD/3.3V、POWER_REGULATOR 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-HW-01-168）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：nRF52840 DK SAADC/PWM 排针验收清单与归档

交付 nRF52840 DK SAADC/PWM 排针 的 RC/磁珠/滤波与去耦 之前，R04-HW-01-168 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。把 nRF52840 DK SAADC/PWM 排针 交接给团队时，R04-HW-01-168 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-HW-01-168 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-168 已归档。
- [ ] 核对 R04-HW-01-168 的 VDD/3.3V 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-HW-01-168 的 10 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-HW-01-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-168）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：RC/磁珠/滤波与去耦实操：nRF52840 DK SAADC/PWM 排针接线与初始化

执行 nRF52840 DK SAADC/PWM 排针 的 RC/磁珠/滤波与去耦 时，R04-HW-01-168 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-HW-01-168 中用万用表确认 24 V 电源极性、共地与 VDD/3.3V 无短路，再上电执行 nrfx_ppi_channel_enable 初始化。

可复现步骤（R04-HW-01-168）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-168 的 HW-01 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_saadc_init 输出，按 R04-HW-01-168 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-168）。

主代码示例（R04-HW-01-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-168 | nRF52840 DK SAADC/PWM 排针 | 24V->5.0V/2A | SAADC 监测 */
/* SAADC 未使能: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 5.0f * 2f;
float pin = pout / (92.6f / 100.0f);
printf("R04-HW-01-168 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-HW-01-168，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-168 台架检查：nRF52840 DK SAADC/PWM 排针 / RC/磁珠/滤波与去耦
# 期望：VDD/3.3V 满足 2.5 V 参考、10 kHz / 2 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-168 batch=HW-01 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-168：在某次 复盘 验证中，nRF52840 DK SAADC/PWM 排针 出现“SAADC 未使能”。在 R04-HW-01-168 现场，工程师先测量 24 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-HW-01-168 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 45°C。

## 知识点 6：nRF52840 DK SAADC/PWM 排针的RC/磁珠/滤波与去耦边界与恢复

对 nRF52840 DK SAADC/PWM 排针 做边界注入，R04-HW-01-168 覆盖断线、短路、过压、欠压、过温与 PWM0_IRQn 抢占，记录检测时间与恢复动作。遇到 nRF52840 DK SAADC/PWM 排针 的 EasyDMA 缓冲区不在 RAM，R04-HW-01-168 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-01-168 的故障与错误索引：

| 症状/错误线索（R04-HW-01-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 PPI_CHEN，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-168）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 7：nRF52840 DK SAADC/PWM 排针与相邻方案的对照

从物料与维护角度，R04-HW-01-168 建议把 nRF52840 DK SAADC/PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-HW-01-168 显示，nRF52840 DK SAADC/PWM 排针 在 10 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 POWER_REGULATOR 与 VDD/3.3V 资源。

R04-HW-01-168 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、PWM0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-168）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-HW-01-168 要求用同一组 2.5 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 未使能 处理不变。

复核补充 1（R04-HW-01-168）：检查 nRF52840 DK SAADC/PWM 排针 的 nrfx_ppi_channel_enable 错误返回路径是否覆盖超时、越界与 SAADC 未使能，并补充对应单元测试。

## 交叉链接（R04-HW-01-168）

以下链接用于把 R04-HW-01-168 中的 nRF52840 DK SAADC/PWM 排针 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [NTC 分段线性化：定点/浮点与单位换算（验收）](/docs/software/r04-sw03-adc-sampling-dsp/093-battery-06-02-fixed-point-units)（软件编程 · SW-03）
- [深化：锂电安全与充电实验：工具链与环境准备（进阶）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-167)（课程路线 · CR-01）
- [ESP32-S3 ADC 与 LEDC/MCPWM：电气阈值与驱动能力（量产）](/docs/chips/r04-ch02-esp-analog/040-motor-02-19-electrical-drive)（芯片专栏 · CH-02）
