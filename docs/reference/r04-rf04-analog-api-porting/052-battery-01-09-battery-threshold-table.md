---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的电池充电/保护阈值表：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-069）。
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
- topic/adc
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF ADC API 对照：电池充电/保护阈值表
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：电池充电/保护阈值表

> 先看结论：STM32/ESP/RP/nRF ADC API 对照 在 基础 场景下做 电池充电/保护阈值表，关键不是单次读数，而是 SAADC_CH_PSELP、P1.01/SAADC_AIN9 与 PWM0_IRQn 三者同时可复现（R04-RF-04-069）。

## 知识点 1：STM32/ESP/RP/nRF ADC API 对照 · 电池充电/保护阈值表：基础结论与边界

开始 STM32/ESP/RP/nRF ADC API 对照 的 电池充电/保护阈值表 之前，R04-RF-04-069 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 基础 阶段处理 STM32/ESP/RP/nRF ADC API 对照 的 电池充电/保护阈值表，R04-RF-04-069 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-04-069 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-069 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 电池与充电）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_PSELP 读回与 88.3% 效率/误差目标同时成立（R04-RF-04-069）。

下表把 R04-RF-04-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | SAADC_CH_PSELP 与 SAADC_SAMPLERATE；接口调用 nrfx_saadc_channel_config / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PWM0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-069 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的STM32/ESP/RP/nRF ADC API 对照

在 R04-RF-04-069 中，STM32/ESP/RP/nRF ADC API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32/ESP/RP/nRF ADC API 对照 的 电池充电/保护阈值表 做温升测试，R04-RF-04-069 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-04-069 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-069）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-069 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：排错路径：电池充电/保护阈值表与SAADC_SAMPLERATE

排查 STM32/ESP/RP/nRF ADC API 对照 的 电池充电/保护阈值表 时，R04-RF-04-069 首先核对 EasyDMA 缓冲区不在 RAM 与 DC/DC 未启动导致电流偏高 的出现条件，而不是直接更换芯片或模块。当 STM32/ESP/RP/nRF ADC API 对照 读数跳动或通信异常，R04-RF-04-069 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-RF-04-069 的故障与错误索引：

| 症状/错误线索（R04-RF-04-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_PSELP 未使能 | 读回 SAADC_CH_PSELP 与 SAADC_SAMPLERATE，量供电 24 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-069）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_PSELP 读回写入复盘表。

## 知识点 4：STM32/ESP/RP/nRF ADC API 对照原理：电池充电/保护阈值表与SAADC_SAMPLERATE

从数据手册视角，STM32/ESP/RP/nRF ADC API 对照 的 电池充电/保护阈值表 对应 SAADC_CH_PSELP、SAADC_SAMPLERATE 与 PWM0_IRQn 三组资源，R04-RF-04-069 逐项列出位域、复位值与写入条件。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-069 先通过 nrfx_saadc_channel_config 初始化，再读回 SAADC_CH_PSELP 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-04-069）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-069）的 电池充电/保护阈值表 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_PSELP 与 SAADC_SAMPLERATE 的实测/读回条件。

公式与口径（R04-RF-04-069）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：电池充电/保护阈值表最终检查：STM32/ESP/RP/nRF ADC API 对照

把 STM32/ESP/RP/nRF ADC API 对照 交接给团队时，R04-RF-04-069 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。量产前复核 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-069 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-04-069 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-069 已归档。
- [ ] 核对 R04-RF-04-069 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELP 与 SAADC_SAMPLERATE，确认 nrfx_saadc_channel_config 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-04-069 的 25 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-04-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-069）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：电池充电/保护阈值表实操：STM32/ESP/RP/nRF ADC API 对照接线与初始化

执行 STM32/ESP/RP/nRF ADC API 对照 的 电池充电/保护阈值表 时，R04-RF-04-069 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-RF-04-069 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-04-069）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-069 的 RF-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELP、SAADC_SAMPLERATE，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-RF-04-069 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-069）。

主代码示例（R04-RF-04-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-04-069 | STM32/ESP/RP/nRF ADC API 对照 | 3.2V/3.65V/2.5V 1000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* EasyDMA 缓冲区不在 RAM: 检查 SAADC_CH_PSELP CONFIG 与 SAADC_SAMPLERATE 使能，充电电流 0.5A */
```

配套台架检查命令（R04-RF-04-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-069 台架检查：STM32/ESP/RP/nRF ADC API 对照 / 电池充电/保护阈值表
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，SAADC_CH_PSELP 读回与写入一致
# 若失败：先查 SAADC_SAMPLERATE 状态位、EasyDMA 缓冲区不在 RAM 与 DC/DC 未启动导致电流偏高，再记录输入 24 V / 负载 5 A
echo "case=R04-RF-04-069 batch=RF-04 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-069：在某次 基础 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-04-069 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELP 发现目标位未按预期生效。该 R04-RF-04-069 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 30°C。

## 知识点 7：STM32/ESP/RP/nRF ADC API 对照跨平台对照与选型

若把 STM32/ESP/RP/nRF ADC API 对照 迁移到其他平台，R04-RF-04-069 要求复用同一组 3.3 V/25 kHz 用例，比较 P1.01/SAADC_AIN9 时序与 EasyDMA 缓冲区不在 RAM 处理差异。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 STM32/ESP/RP/nRF ADC API 对照 时，R04-RF-04-069 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_channel_config 调用。

R04-RF-04-069 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELP、PWM0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-069）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-RF-04-069 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 交叉链接（R04-RF-04-069）

以下链接用于把 R04-RF-04-069 中的 STM32/ESP/RP/nRF ADC API 对照 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RC snubber 吸收振铃：电量计与均衡策略（实战）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-026)（硬件开发 · HW-07）
- [深化：图遍历 BFS 与 DFS：项目复盘与持续改进（实战）](/docs/software/sw-03-deepen/017-shenhua-obj09-asp29)（软件编程 · SW-03）
- [纹波与 ADC 噪声排查：核心概念与术语（对照）](/docs/course/r04-cr09-project-troubleshoot-route/056-power-04-02-concepts-terms)（课程路线 · CR-09）
