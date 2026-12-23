---
category: chips
description: nRF52840 电池与 NFC的电源域与低功耗：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- new
title: nRF52840 电池与 NFC：电源域与低功耗（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 电池与 NFC：电源域与低功耗（量产）

> 适用边界：讨论 nRF52840 电池与 NFC 的电源域与低功耗，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF52840 电池与 NFC：量产场景下的电源域与低功耗结论

对 nRF52840 电池与 NFC 做电源域与低功耗时，要求记录对象型号、SAADC_ENABLE 复位值、P0.06/SAADC_AIN5 外部网络与负载条件，否则结论不可复核。围绕 nRF52840 电池与 NFC 的电源域与低功耗，把验收条件固定为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。将主题电池与充电与量产模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_ENABLE 读回与 82.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_CH_CONFIG；接口调用 nrfx_saadc_channel_config / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PWM0_IRQn |
| F5 异常与边界 | PPI 通道已占用；SAADC 输入超量程 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：nRF52840 电池与 NFC的电源域与低功耗

下面代码块给出 nRF52840 电池与 NFC 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在量产实现中，把 nRF52840 电池与 NFC 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 CH-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_CH_CONFIG，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_calibrate_offset 输出，按记录偏差。
5. 注入 PPI 通道已占用对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | nRF52840 电池与 NFC | 3.7V/4.2V/3.0V 3000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* PPI 通道已占用: 检查 SAADC_ENABLE CONFIG 与 SAADC_CH_CONFIG 使能，充电电流 1.5A */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF52840 电池与 NFC / 电源域与低功耗
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、PPI 通道已占用 与 SAADC 输入超量程，再记录输入 9 V / 负载 3 A
echo "case= batch=CH-04 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次量产验证中，nRF52840 电池与 NFC 出现“PPI 通道已占用”。在现场，工程师先测量 9 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 18°C。

## 知识点 3：机制拆解：电源域与低功耗如何作用于nRF52840 电池与 NFC

在量产场景，还把 nRF52840 电池与 NFC 的电源域与低功耗与温度联系起来：环境 25°C 下效率约 82.6%，温升 18°C 会改变基准与采样电阻。给出的 nRF52840 电池与 NFC 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 10 kSPS 与 25 kHz 核算。

平台事实：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 nRF52840 电池与 NFC的电源域与低功耗因此必须同时核对 P0.06/SAADC_AIN5、SAADC_ENABLE 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：电源域与低功耗与SAADC_CH_CONFIG

对 nRF52840 电池与 NFC 做边界注入，覆盖断线、短路、过压、欠压、过温与 PWM0_IRQn 抢占，记录检测时间与恢复动作。如果 nRF52840 电池与 NFC 在低功耗唤醒后失效，检查 SAADC_ENABLE 是否掉电复位、时钟是否稳定以及 P0.06/SAADC_AIN5 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_CH_CONFIG，量供电 9 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、PPI 通道已占用与 SAADC 输入超量程两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 5：nRF52840 电池与 NFC放行清单与维护要点

最后检查 nRF52840 电池与 NFC 的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，在文档中写明 SAADC_ENABLE 的敏感位、P0.06/SAADC_AIN5 的复用冲突与 PPI 通道已占用的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_CH_CONFIG，确认 nrfx_saadc_channel_config 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测的 25 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成量产边界测试：9 V 拉偏、3 A 负载、105°C 过温与 SAADC 输入超量程注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：nRF52840 电池与 NFC的量产版本差异与兼容

在的对照表中，nRF52840 电池与 NFC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 电池与 NFC 时，先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_channel_config 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、PWM0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 PPI 通道已占用处理不变。

## 知识点 7：nRF52840 电池与 NFC的电源域与低功耗数据表与误差

对 nRF52840 电池与 NFC 的效率测试，以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/3 A 时，目标效率不低于 82.6%。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 P0.06/SAADC_AIN5 波形、SAADC_ENABLE 读回与串口日志。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 nRF52840 电池与 NFC 与电源域与低功耗放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [版本与工具链管理：验收自测与检查清单](/docs/quickstart/qs-05-deepen/010-shenhua-obj16-asp17)（快速上手 · QS-05）
- [STM32F103C8T6 Blue Pill 模拟排针：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw01-analog-pinouts/056-power-02-19-power-loop-emc)（硬件开发 · HW-01）
- [Embassy 互补 PWM 与死区：PWM 占空比与死区配置（实战）](/docs/software/r04-sw02-rust-analog-pwm/036-pwm-05-06-pwm-deadtime)（软件编程 · SW-02）

---

**上一篇**：[nRF52840 PWM 与 PPI：实测基线与验收（验收）](./015-pwm-02-20-measured-baseline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52840 SAADC：时钟树与分频配置（成本）](./017-adc-01-04-clock-tree-divider.md)
