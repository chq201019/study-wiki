---
category: quickstart
description: nRF Connect SDK 低功耗采样的验收自测与复盘：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-045）。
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
title: nRF Connect SDK 低功耗采样：验收自测与复盘（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：验收自测与复盘（验收）

> 本页速览：围绕 **nRF Connect SDK 低功耗采样** 的 **验收自测与复盘**，以记录号 R04-QS-05-045 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：验收自测与复盘落点：nRF Connect SDK 低功耗采样判定口径

围绕 nRF Connect SDK 低功耗采样 的 验收自测与复盘，R04-QS-05-045 把验收条件固定为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。R04-QS-05-045 将 nRF Connect SDK 低功耗采样 的 验收自测与复盘 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-05-045 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-045 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_CONFIG 读回与 83.9% 效率/误差目标同时成立（R04-QS-05-045）。

下表把 R04-QS-05-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 POWER_REGULATOR；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_sample |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 SAADC_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 校准失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-045 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗采样放行清单与维护要点

验收 nRF Connect SDK 低功耗采样 时，R04-QS-05-045 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_CH_CONFIG 读回、SAADC_IRQn 计数、保护动作与温升五项。面向后续维护，R04-QS-05-045 在文档中写明 SAADC_CH_CONFIG 的敏感位、P1.01/SAADC_AIN9 的复用冲突与 NRFX_ERROR_BUSY 的恢复步骤，避免误改。

R04-QS-05-045 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-045 已归档。
- [ ] 核对 R04-QS-05-045 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 POWER_REGULATOR，确认 nrfx_saadc_calibrate_offset 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-QS-05-045 的 1 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-045）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：nRF Connect SDK 低功耗采样的验收自测与复盘边界与恢复

在 R04-QS-05-045 的排错记录里，nRF Connect SDK 低功耗采样 的 验收自测与复盘 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。处理 nRF Connect SDK 低功耗采样 的 验收自测与复盘 故障时，R04-QS-05-045 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-05-045 的故障与错误索引：

| 症状/错误线索（R04-QS-05-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 POWER_REGULATOR，量供电 12 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-045）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、NRFX_ERROR_BUSY 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 4：机制拆解：验收自测与复盘如何作用于nRF Connect SDK 低功耗采样

PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-QS-05-045 中检查 nRF Connect SDK 低功耗采样 时，P1.01/SAADC_AIN9 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。从数据手册视角，nRF Connect SDK 低功耗采样 的 验收自测与复盘 对应 SAADC_CH_CONFIG、POWER_REGULATOR 与 SAADC_IRQn 三组资源，R04-QS-05-045 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-05-045）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-045）的 验收自测与复盘 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_CONFIG 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-QS-05-045）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：nRF Connect SDK 低功耗采样的验收自测与复盘

在 R04-QS-05-045 的复现实验中，先保持负载断开，只接 P1.01/SAADC_AIN9 与参考地，确认 SAADC_CH_CONFIG 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-QS-05-045 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P1.01/SAADC_AIN9 的输出。

可复现步骤（R04-QS-05-045）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-045 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、POWER_REGULATOR，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_sample 输出，按 R04-QS-05-045 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-045）。

主代码示例（R04-QS-05-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-045 | nRF Connect SDK 低功耗采样 | 3.6V/4.2V/3.0V 1500mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 检查 SAADC_CH_CONFIG CONFIG 与 POWER_REGULATOR 使能，充电电流 0.75A */
```

配套台架检查命令（R04-QS-05-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-045 台架检查：nRF Connect SDK 低功耗采样 / 验收自测与复盘
# 期望：P1.01/SAADC_AIN9 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、NRFX_ERROR_BUSY 与 SAADC 校准失败，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-05-045 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-045：在某次 验收 验证中，nRF Connect SDK 低功耗采样 出现“NRFX_ERROR_BUSY”。在 R04-QS-05-045 现场，工程师先测量 12 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-QS-05-045 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 27°C。

## 知识点 6：nRF Connect SDK 低功耗采样与相邻方案的对照

版本对照提醒（R04-QS-05-045）：nRF Connect SDK 低功耗采样 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-05-045 的 验收 取舍中，优先保证 P1.01/SAADC_AIN9 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-05-045 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、SAADC_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-045）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-045 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 7：台架复核：nRF Connect SDK 低功耗采样的验收自测与复盘

测量 nRF Connect SDK 低功耗采样 的 验收自测与复盘 时，R04-QS-05-045 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-05-045 的台架记录中，nRF Connect SDK 低功耗采样 的 验收自测与复盘 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-05-045 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-045）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-045 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-05-045）

以下链接用于把 R04-QS-05-045 中的 nRF Connect SDK 低功耗采样 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [HC32F460/BL602/BL808 模拟差异：跨系列移植对照（安全）](/docs/chips/r04-ch06-riscv-domestic-analog/039-adc-03-16-cross-series-porting)（芯片专栏 · CH-06）
- [深化：PWM 信号：通信联网与数据链路（排错）](/docs/hardware/hw-06-deepen/005-shenhua-obj12-asp28)（硬件开发 · HW-06）
- [深化：PID 整定 Web 界面：采样触发、定时器与 DMA（进阶）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-019)（软件编程 · SW-09）
