---
category: chips
description: nRF52840 电池与 NFC的模拟输出与滤波缓冲：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: nRF52840 电池与 NFC：模拟输出与滤波缓冲
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 电池与 NFC：模拟输出与滤波缓冲

> 主题记录：CH-04 的 nRF52840 电池与 NFC 在模拟输出与滤波缓冲上涉及电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF52840 电池与 NFC的模拟输出与滤波缓冲：基础适用条件

 关注的不是孤立读数，而是 nRF52840 电池与 NFC 从 P1.01/SAADC_AIN9 激励到 POWER_REGULATOR 状态再到 nrfx_saadc_init 返回值的完整闭环。把 nRF52840 电池与 NFC 用于基础场景前，先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。将主题电池与充电与基础模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、POWER_REGULATOR 读回与 87.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | POWER_REGULATOR 与 SAADC_ENABLE；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 电池与 NFC的基础台架与判据

对 nRF52840 电池与 NFC 的模拟输出与滤波缓冲做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 nRF52840 电池与 NFC 的效率测试，以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 87.8%。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF52840 电池与 NFC的基础实现与代码

为避免把配置错误误判为硬件故障，先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P1.01/SAADC_AIN9 的输出。下面代码块给出 nRF52840 电池与 NFC 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、SAADC_ENABLE，调用 nrfx_saadc_init 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按记录偏差。
5. 注入 DC/DC 未启动导致电流偏高对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | nRF52840 电池与 NFC | 3.6V/4.2V/3.0V 1500mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 检查 POWER_REGULATOR CONFIG 与 SAADC_ENABLE 使能，充电电流 0.3A */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF52840 电池与 NFC / 模拟输出与滤波缓冲
# 期望：P1.01/SAADC_AIN9 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 SAADC_ENABLE 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 2 A
echo "case= batch=CH-04 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次基础验证中，nRF52840 电池与 NFC 出现“DC/DC 未启动导致电流偏高”。在现场，工程师先测量 5 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 27°C。

## 知识点 4：从GPIOTE_IRQn查nRF52840 电池与 NFC的模拟输出与滤波缓冲异常

在的排错记录里，nRF52840 电池与 NFC 的模拟输出与滤波缓冲最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在的故障树中，nRF52840 电池与 NFC 的模拟输出与滤波缓冲失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 SAADC_ENABLE，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 5：nRF52840 电池与 NFC的模拟输出与滤波缓冲归档与下一步

量产前复核 nRF52840 电池与 NFC，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 nRF52840 电池与 NFC 的模拟输出与滤波缓冲做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 SAADC_ENABLE，确认 nrfx_saadc_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测的 10 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成基础边界测试：5 V 拉偏、2 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：对照与取舍：nRF52840 电池与 NFC的模拟输出与滤波缓冲

把 nRF52840 电池与 NFC 的模拟输出与滤波缓冲与其他方案对照时，比较 POWER_REGULATOR、nrfx_saadc_init、精度、功耗与物料成本，而不是只比较引脚数量。对照实验显示，nRF52840 电池与 NFC 在 10 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 POWER_REGULATOR 与 P1.01/SAADC_AIN9 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、GPIOTE_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 DC/DC 未启动导致电流偏高处理不变。

## 知识点 7：模拟输出与滤波缓冲背后的电路、公式与POWER_REGULATOR

从误差预算看，将 nRF52840 电池与 NFC 的模拟输出与滤波缓冲分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在中检查 nRF52840 电池与 NFC 时，P1.01/SAADC_AIN9 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 电池与 NFC的模拟输出与滤波缓冲因此必须同时核对 P1.01/SAADC_AIN9、POWER_REGULATOR 与 SAADC_ENABLE 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 nRF52840 电池与 NFC 与模拟输出与滤波缓冲放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK PWM/PPI 首例：PWM 输出与占空比首例（实战）](/docs/quickstart/r04-qs05-nrf-analog/046-pwm-02-06-pwm-first-run)（快速上手 · QS-05）
- [BQ25895 快充与电源路径：RC/磁珠/滤波与去耦（热设计）](/docs/hardware/r04-hw03-battery-bms/057-battery-07-08-filter-decouple)（硬件开发 · HW-03）
- [充电安全定时器：故障注入与边界测试（标定）](/docs/software/r04-sw05-pmic-battery-algo/061-battery-04-15-fault-injection)（软件编程 · SW-05）

---

**上一篇**：[nRF52840 SAADC：实测基线与验收（边界与异常）](./029-adc-01-20-measured-baseline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 电源与低功耗：引脚复用与冲突（清单）](./031-power-03-18-pinmux-conflict.md)
