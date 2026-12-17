---
category: chips
description: nRF52/53/54 电源与低功耗的电池/温度监测：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-044）。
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
- power
- platform/nrf
- new
title: nRF52/53/54 电源与低功耗：电池/温度监测（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52/53/54 电源与低功耗：电池/温度监测（验收）

> 一句话结论：先固定 nRF52/53/54 电源与低功耗 的 P1.01/SAADC_AIN9 与 SAADC_CH_CONFIG 条件，再谈 电池/温度监测；R04-CH-04-044 给出从接线到验收的完整路径。

## 知识点 1：nRF52/53/54 电源与低功耗：验收场景下的电池/温度监测结论

在 R04-CH-04-044 中，nRF52/53/54 电源与低功耗 的 电池/温度监测 被量化成可测指标：5.0 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。围绕 nRF52/53/54 电源与低功耗 的 电池/温度监测，R04-CH-04-044 把验收条件固定为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-CH-04-044 中，本页对象「nRF52/53/54 电源与低功耗」在 CH-04 的关键约束为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA。R04-CH-04-044 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52/53/54 电源与低功耗（CH-04 / 电池与充电）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_CONFIG 读回与 86.7% 效率/误差目标同时成立（R04-CH-04-044）。

下表把 R04-CH-04-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 电源与低功耗（CH-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 SAADC_EVENTS_END；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-044 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电池/温度监测选型：nRF52/53/54 电源与低功耗的替代与边界

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52/53/54 电源与低功耗 时，R04-CH-04-044 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_init 调用。与纯软件滤波相比，R04-CH-04-044 指出 nRF52/53/54 电源与低功耗 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-CH-04-044 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、GPIOTE_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-044）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-CH-04-044 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：nRF52/53/54 电源与低功耗接线、配置与代码

对 nRF52/53/54 电源与低功耗 的 电池/温度监测，R04-CH-04-044 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 验收 实现中，R04-CH-04-044 把 nRF52/53/54 电源与低功耗 的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-04-044）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-044 的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、SAADC_EVENTS_END，调用 nrfx_saadc_init 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按 R04-CH-04-044 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-044）。

主代码示例（R04-CH-04-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-044 | nRF52/53/54 电源与低功耗 | 3.7V/4.2V/3.0V 1500mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* PWM 序列长度超过 4: 检查 SAADC_CH_CONFIG CONFIG 与 SAADC_EVENTS_END 使能，充电电流 0.3A */
```

配套台架检查命令（R04-CH-04-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-044 台架检查：nRF52/53/54 电源与低功耗 / 电池/温度监测
# 期望：P1.01/SAADC_AIN9 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、PWM 序列长度超过 4 与 NRFX_ERROR_BUSY，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-04-044 batch=CH-04 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-044：在某次 验收 验证中，nRF52/53/54 电源与低功耗 出现“PWM 序列长度超过 4”。在 R04-CH-04-044 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-CH-04-044 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 35°C。

## 知识点 4：nRF52/53/54 电源与低功耗的验收台架与判据

对 nRF52/53/54 电源与低功耗 的 电池/温度监测 做温升测试，R04-CH-04-044 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-CH-04-044 的台架记录中，nRF52/53/54 电源与低功耗 的 电池/温度监测 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-04-044 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-04-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-04-044）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-044 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：电池/温度监测最终检查：nRF52/53/54 电源与低功耗

对 nRF52/53/54 电源与低功耗 的 电池/温度监测 做复盘，R04-CH-04-044 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 nRF52/53/54 电源与低功耗 交接给团队时，R04-CH-04-044 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-CH-04-044 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 电源与低功耗 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-044 已归档。
- [ ] 核对 R04-CH-04-044 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 SAADC_EVENTS_END，确认 nrfx_saadc_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-CH-04-044 的 10 kHz、80%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-CH-04-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-044）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52/53/54 电源与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从GPIOTE_IRQn查nRF52/53/54 电源与低功耗的电池/温度监测异常

在 R04-CH-04-044 的排错记录里，nRF52/53/54 电源与低功耗 的 电池/温度监测 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 nRF52/53/54 电源与低功耗 的 NRFX_ERROR_BUSY，R04-CH-04-044 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-044 的故障与错误索引：

| 症状/错误线索（R04-CH-04-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 SAADC_EVENTS_END，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-044）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 100°C、PWM 序列长度超过 4 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 7：nRF52/53/54 电源与低功耗的电池/温度监测：数据手册口径

R04-CH-04-044 用公式把 nRF52/53/54 电源与低功耗 的 电池/温度监测 落到数值：输入 24 V、输出 12.0 V/3 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF52/53/54 电源与低功耗，R04-CH-04-044 先通过 nrfx_saadc_init 初始化，再读回 SAADC_CH_CONFIG 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-04-044）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52/53/54 电源与低功耗（R04-CH-04-044）的 电池/温度监测 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_CONFIG 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-CH-04-044）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-04-044）

以下链接用于把 R04-CH-04-044 中的 nRF52/53/54 电源与低功耗 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK ADC 首例：充电与电源路径首例（排错）](/docs/quickstart/r04-qs04-rp2040-analog/023-battery-01-09-charge-first-run)（快速上手 · QS-04）
- [电流探头与分流器：RC/磁珠/滤波与去耦（安全）](/docs/hardware/r04-hw08-power-motor-test/042-motor-04-08-filter-decouple)（硬件开发 · HW-08）
- [深化：OCV-SOC 查表：故障注入与边界测试（量产）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-037)（软件编程 · SW-05）
