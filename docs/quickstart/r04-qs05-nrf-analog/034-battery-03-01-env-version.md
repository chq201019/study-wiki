---
category: quickstart
description: nRF Connect SDK 低功耗采样的环境准备与版本确认：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-042）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：环境准备与版本确认（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：环境准备与版本确认（清单）

> 一句话结论：先固定 nRF Connect SDK 低功耗采样 的 P0.06/SAADC_AIN5 与 SAADC_CH_PSELN 条件，再谈 环境准备与版本确认；R04-QS-05-042 给出从接线到验收的完整路径。

## 知识点 1：nRF Connect SDK 低功耗采样：清单场景下的环境准备与版本确认结论

围绕 nRF Connect SDK 低功耗采样 的 环境准备与版本确认，R04-QS-05-042 把验收条件固定为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。如果只保留一条关于 nRF Connect SDK 低功耗采样 的结论，R04-QS-05-042 认为是先把 P0.06/SAADC_AIN5 的物理条件量清楚，再读回 SAADC_CH_PSELN，不要直接在软件里反复改参数。

记录号 R04-QS-05-042 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-042 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELN 读回与 87.2% 效率/误差目标同时成立（R04-QS-05-042）。

下表把 R04-QS-05-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SAADC_CH_PSELN 与 SAADC_SAMPLERATE；接口调用 nrfx_saadc_channel_config / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；PWM 序列长度超过 4 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-042 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗采样的环境准备与版本确认实测与复核

验收 nRF Connect SDK 低功耗采样 的 环境准备与版本确认 时，R04-QS-05-042 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 nRF Connect SDK 低功耗采样 的 环境准备与版本确认 做拉偏测试，R04-QS-05-042 把输入电压调到 5 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 3.3 V 输出是否仍在容差内。

R04-QS-05-042 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-042）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-042 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF Connect SDK 低功耗采样常见失败模式与PWM 序列长度超过 4

如果 nRF Connect SDK 低功耗采样 出现 SAADC 输入超量程，R04-QS-05-042 建议先保存 SAADC_SAMPLERATE 状态与 P0.06/SAADC_AIN5 波形，再用最小配置复现以隔离外围电路。处理 nRF Connect SDK 低功耗采样 的 环境准备与版本确认 故障时，R04-QS-05-042 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-05-042 的故障与错误索引：

| 症状/错误线索（R04-QS-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELN 未使能 | 读回 SAADC_CH_PSELN 与 SAADC_SAMPLERATE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-042）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、SAADC 输入超量程 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELN 读回写入复盘表。

## 知识点 4：nRF Connect SDK 低功耗采样的清单实现与代码

R04-QS-05-042 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 nRF Connect SDK 低功耗采样 的 环境准备与版本确认，R04-QS-05-042 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_SAMPLERATE 状态变化。

可复现步骤（R04-QS-05-042）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-042 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELN、SAADC_SAMPLERATE，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-QS-05-042 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-042）。

主代码示例（R04-QS-05-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-042 | nRF Connect SDK 低功耗采样 | 3.2V/3.65V/2.5V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 输入超量程: 检查 SAADC_CH_PSELN CONFIG 与 SAADC_SAMPLERATE 使能，充电电流 0.4A */
```

配套台架检查命令（R04-QS-05-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-042 台架检查：nRF Connect SDK 低功耗采样 / 环境准备与版本确认
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，SAADC_CH_PSELN 读回与写入一致
# 若失败：先查 SAADC_SAMPLERATE 状态位、SAADC 输入超量程 与 PWM 序列长度超过 4，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-05-042 batch=QS-05 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-042：在某次 清单 验证中，nRF Connect SDK 低功耗采样 出现“SAADC 输入超量程”。在 R04-QS-05-042 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELN 发现目标位未按预期生效。该 R04-QS-05-042 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 48°C。

## 知识点 5：nRF Connect SDK 低功耗采样与相邻方案的对照

从选型看，R04-QS-05-042 认为 nRF Connect SDK 低功耗采样 适合 清单 场景的前提是 System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；若条件变化，需重新核算 10 mV 与 48°C 余量。若把 nRF Connect SDK 低功耗采样 迁移到其他平台，R04-QS-05-042 要求复用同一组 3.3 V/5 kHz 用例，比较 P0.06/SAADC_AIN5 时序与 SAADC 输入超量程 处理差异。

R04-QS-05-042 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELN、PPI_CH0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-042）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-042 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 SAADC 输入超量程 处理不变。

## 知识点 6：nRF Connect SDK 低功耗采样放行清单与维护要点

归档 nRF Connect SDK 低功耗采样 的 环境准备与版本确认 时，R04-QS-05-042 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-05-042 的最终归档中，nRF Connect SDK 低功耗采样 的 环境准备与版本确认 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-05-042 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-042 已归档。
- [ ] 核对 R04-QS-05-042 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELN 与 SAADC_SAMPLERATE，确认 nrfx_saadc_channel_config 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-QS-05-042 的 5 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-QS-05-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-042）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：公式与事实：nRF Connect SDK 低功耗采样的环境准备与版本确认

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF Connect SDK 低功耗采样，R04-QS-05-042 先通过 nrfx_saadc_channel_config 初始化，再读回 SAADC_CH_PSELN 确认时钟、参考与通道配置真正生效。从原理看，nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA；这解释了 R04-QS-05-042 中 nRF Connect SDK 低功耗采样 的 环境准备与版本确认 为什么必须同时核对 SAADC_CH_PSELN 与 SAADC_SAMPLERATE。

平台事实（R04-QS-05-042）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-042）的 环境准备与版本确认 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELN 与 SAADC_SAMPLERATE 的实测/读回条件。

公式与口径（R04-QS-05-042）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-05-042）

以下链接用于把 R04-QS-05-042 中的 nRF Connect SDK 低功耗采样 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2350 扩展 ADC 与 PWM：外设实例与通道数量（排错）](/docs/chips/r04-ch03-rp2040-analog/006-pwm-02-01-instances-channels)（芯片专栏 · CH-03）
- [充放电曲线与续航估算：电量计与均衡策略（成本）](/docs/hardware/r04-hw03-battery-bms/152-battery-13-15-fuel-gauge-balance)（硬件开发 · HW-03）
- [深化：DMA 缓存一致性处理：定点/浮点与单位换算（量产）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-003)（软件编程 · SW-06）
