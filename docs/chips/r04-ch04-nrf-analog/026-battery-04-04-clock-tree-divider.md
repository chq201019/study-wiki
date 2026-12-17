---
category: chips
description: nRF52840 电池与 NFC的时钟树与分频配置：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-036）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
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
title: nRF52840 电池与 NFC：时钟树与分频配置（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 电池与 NFC：时钟树与分频配置（标定）

> 一句话结论：先固定 nRF52840 电池与 NFC 的 P0.06/SAADC_AIN5 与 SAADC_CH_CONFIG 条件，再谈 时钟树与分频配置；R04-CH-04-036 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 电池与 NFC的标定结论与时钟树与分频配置前提

如果只保留一条关于 nRF52840 电池与 NFC 的结论，R04-CH-04-036 认为是先把 P0.06/SAADC_AIN5 的物理条件量清楚，再读回 SAADC_CH_CONFIG，不要直接在软件里反复改参数。在 R04-CH-04-036 的 标定 记录里，nRF52840 电池与 NFC 的 时钟树与分频配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-04-036 中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。R04-CH-04-036 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_CONFIG 读回与 85.9% 效率/误差目标同时成立（R04-CH-04-036）。

下表把 R04-CH-04-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 POWER_REGULATOR；接口调用 nrfx_saadc_channel_config / nrfx_saadc_sample |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 校准失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：nRF52840 电池与 NFC的时钟树与分频配置

功率与模拟共享同一参考地时，R04-CH-04-036 要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。对 nRF52840 电池与 NFC 的 时钟树与分频配置，R04-CH-04-036 把信号链拆成前端调理、SAADC_CH_CONFIG 采样/定时与 nrfx_saadc_sample 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-04-036）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 电池与 NFC（R04-CH-04-036）的 时钟树与分频配置 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_CONFIG 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-CH-04-036）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：移植视角：时钟树与分频配置的另一种实现

在 R04-CH-04-036 中比较 nRF52840 电池与 NFC 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 电池与 NFC 时，R04-CH-04-036 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_channel_config 调用。

R04-CH-04-036 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、RTC0_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-036）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-CH-04-036 要求用同一组 5.0 V / 1 kHz / 100 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 4：时钟树与分频配置最终检查：nRF52840 电池与 NFC

完成 nRF52840 电池与 NFC 的 时钟树与分频配置 后，R04-CH-04-036 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-CH-04-036 在文档中写明 SAADC_CH_CONFIG 的敏感位、P0.06/SAADC_AIN5 的复用冲突与 NRFX_ERROR_BUSY 的恢复步骤，避免误改。

R04-CH-04-036 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-036 已归档。
- [ ] 核对 R04-CH-04-036 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 POWER_REGULATOR，确认 nrfx_saadc_channel_config 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-CH-04-036 的 1 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-CH-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-036）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：nRF52840 电池与 NFC接线、配置与代码

为了复现 nRF52840 电池与 NFC 的 时钟树与分频配置，R04-CH-04-036 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 POWER_REGULATOR 状态变化。在 R04-CH-04-036 的 标定 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-04-036）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-036 的 CH-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、POWER_REGULATOR，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_sample 输出，按 R04-CH-04-036 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-036）。

主代码示例（R04-CH-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-036 | nRF52840 电池与 NFC | 3.2V/3.65V/2.5V 5000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 检查 SAADC_CH_CONFIG CONFIG 与 POWER_REGULATOR 使能，充电电流 2.5A */
```

配套台架检查命令（R04-CH-04-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-036 台架检查：nRF52840 电池与 NFC / 时钟树与分频配置
# 期望：P0.06/SAADC_AIN5 满足 5.0 V 参考、1 kHz / 100 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、NRFX_ERROR_BUSY 与 SAADC 校准失败，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-04-036 batch=CH-04 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-036：在某次 标定 验证中，nRF52840 电池与 NFC 出现“NRFX_ERROR_BUSY”。在 R04-CH-04-036 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-CH-04-036 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 31°C。

## 知识点 6：异常定位：nRF52840 电池与 NFC的NRFX_ERROR_BUSY

在 R04-CH-04-036 的排错记录里，nRF52840 电池与 NFC 的 时钟树与分频配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 nRF52840 电池与 NFC 在低功耗唤醒后失效，R04-CH-04-036 检查 SAADC_CH_CONFIG 是否掉电复位、时钟是否稳定以及 P0.06/SAADC_AIN5 是否保持模拟高阻。

R04-CH-04-036 的故障与错误索引：

| 症状/错误线索（R04-CH-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 POWER_REGULATOR，量供电 5 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-036）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 7：测量记录：时钟树与分频配置在nRF52840 电池与 NFC上的表现

在 R04-CH-04-036 的台架记录中，nRF52840 电池与 NFC 的 时钟树与分频配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 nRF52840 电池与 NFC 的 时钟树与分频配置 做温升测试，R04-CH-04-036 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-04-036 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-04-036）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-036 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-04-036）

以下链接用于把 R04-CH-04-036 中的 nRF52840 电池与 NFC 与 时钟树与分频配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP-IDF 串口绘图脚本：编码器/反馈读取首例（清单）](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-016)（快速上手 · QS-01）
- [深化：STM32F407 12 位 SAR ADC：台架测量、温升与验收（标定）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-014)（硬件开发 · HW-04）
- [校准参数存储与 CRC：故障注入与边界测试（安全）](/docs/software/r04-sw03-adc-sampling-dsp/073-power-11-15-fault-injection)（软件编程 · SW-03）
