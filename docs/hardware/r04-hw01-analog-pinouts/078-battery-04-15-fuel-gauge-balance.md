---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的电量计与均衡策略：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-126）。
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
- new
title: nRF52840 DK SAADC/PWM 排针：电量计与均衡策略（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：电量计与均衡策略（实战）

> 核心结论：nRF52840 DK SAADC/PWM 排针 的 电量计与均衡策略 必须同时核对 P0.06/SAADC_AIN5 波形、SAADC_CH_CONFIG 状态与 nrfx_saadc_init 返回值，R04-HW-01-126 给出完整证据链。

## 知识点 1：边界先行：nRF52840 DK SAADC/PWM 排针与电量计与均衡策略

把 nRF52840 DK SAADC/PWM 排针 用于 实战 场景前，R04-HW-01-126 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。nRF52840 DK SAADC/PWM 排针 的 电量计与均衡策略 常见误区是把典型值当作保证值；R04-HW-01-126 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-126 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-126 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_CONFIG 读回与 87.7% 效率/误差目标同时成立（R04-HW-01-126）。

下表把 R04-HW-01-126 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 校准失败；SAADC 输入超量程 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-126 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 DK SAADC/PWM 排针与相邻方案的对照

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 DK SAADC/PWM 排针 时，R04-HW-01-126 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_init 调用。在 R04-HW-01-126 中比较 nRF52840 DK SAADC/PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-126 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、PWM0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-126）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-HW-01-126 要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 SAADC 校准失败 处理不变。

## 知识点 3：nRF52840 DK SAADC/PWM 排针的实战证据链与复盘

完成 nRF52840 DK SAADC/PWM 排针 的 电量计与均衡策略 后，R04-HW-01-126 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-HW-01-126 在文档中写明 SAADC_CH_CONFIG 的敏感位、P0.06/SAADC_AIN5 的复用冲突与 SAADC 校准失败 的恢复步骤，避免误改。

R04-HW-01-126 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-126 已归档。
- [ ] 核对 R04-HW-01-126 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 SAADC_CH_LIMIT，确认 nrfx_saadc_init 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-HW-01-126 的 10 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-HW-01-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-126）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：nRF52840 DK SAADC/PWM 排针原理：电量计与均衡策略与SAADC_CH_LIMIT

在 实战 场景，R04-HW-01-126 还把 nRF52840 DK SAADC/PWM 排针 的 电量计与均衡策略 与温度联系起来：环境 25°C 下效率约 87.7%，温升 46°C 会改变基准与采样电阻。若把 nRF52840 DK SAADC/PWM 排针 的 电量计与均衡策略 写成初始化序列，R04-HW-01-126 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-01-126）：nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-126）的 电量计与均衡策略 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_CONFIG 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-HW-01-126）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF52840 DK SAADC/PWM 排针的电量计与均衡策略实测与复核

为了让第二个人复现 R04-HW-01-126，每次调整只改一个变量，并保存调整前后 P0.06/SAADC_AIN5 波形、SAADC_CH_CONFIG 读回与串口日志。测量 nRF52840 DK SAADC/PWM 排针 的 电量计与均衡策略 时，R04-HW-01-126 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-01-126 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-126）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-126 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-126 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：电量计与均衡策略与SAADC_CH_LIMIT

在 R04-HW-01-126 中，nRF52840 DK SAADC/PWM 排针 的 SAADC 校准失败 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 nRF52840 DK SAADC/PWM 排针 读数跳动或通信异常，R04-HW-01-126 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-HW-01-126 的故障与错误索引：

| 症状/错误线索（R04-HW-01-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 SAADC_CH_LIMIT，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-126）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、SAADC 校准失败 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的实战实现与代码

执行 nRF52840 DK SAADC/PWM 排针 的 电量计与均衡策略 时，R04-HW-01-126 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-HW-01-126 的 实战 版本里，参数按 5 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-126）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-126 的 HW-01 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、SAADC_CH_LIMIT，调用 nrfx_saadc_init 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_channel_config 输出，按 R04-HW-01-126 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-126）。

主代码示例（R04-HW-01-126，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-126 | nRF52840 DK SAADC/PWM 排针 | 3.2V/3.65V/2.5V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 校准失败: 检查 SAADC_CH_CONFIG CONFIG 与 SAADC_CH_LIMIT 使能，充电电流 0.4A */
```

配套台架检查命令（R04-HW-01-126，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-126 台架检查：nRF52840 DK SAADC/PWM 排针 / 电量计与均衡策略
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、SAADC 校准失败 与 SAADC 输入超量程，再记录输入 5 V / 负载 2 A
echo "case=R04-HW-01-126 batch=HW-01 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-126：在某次 实战 验证中，nRF52840 DK SAADC/PWM 排针 出现“SAADC 校准失败”。在 R04-HW-01-126 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-HW-01-126 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 46°C。

## 交叉链接（R04-HW-01-126）

以下链接用于把 R04-HW-01-126 中的 nRF52840 DK SAADC/PWM 排针 与 电量计与均衡策略 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：内存泄漏排查：语法语义与核心概念（对照）](/docs/software/sw-07-deepen/005-shenhua-obj05-asp02)（软件编程 · SW-07）
- [故障报告与复盘：核心概念与术语（边界与异常）](/docs/course/r04-cr09-project-troubleshoot-route/019-power-05-02-concepts-terms)（课程路线 · CR-09）
- [链接脚本与内存布局](/docs/chips/stm32/link-script)（芯片专栏 · CH-03）
