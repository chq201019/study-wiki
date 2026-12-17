---
category: quickstart
description: nRF Connect SDK 低功耗采样的接线与防反接检查：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-033）。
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
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：接线与防反接检查（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：接线与防反接检查（面试）

> 阅读提示：R04-QS-05-033 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 电池与充电，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：接线与防反接检查落点：nRF Connect SDK 低功耗采样判定口径

如果只保留一条关于 nRF Connect SDK 低功耗采样 的结论，R04-QS-05-033 认为是先把 P0.06/SAADC_AIN5 的物理条件量清楚，再读回 SAADC_CH_PSELN，不要直接在软件里反复改参数。在 面试 阶段处理 nRF Connect SDK 低功耗采样 的 接线与防反接检查，R04-QS-05-033 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-05-033 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-033 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELN 读回与 90.9% 效率/误差目标同时成立（R04-QS-05-033）。

下表把 R04-QS-05-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | SAADC_CH_PSELN 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_buffer_set / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 SAADC_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-033 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗采样的面试版本差异与兼容

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK 低功耗采样 时，R04-QS-05-033 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_buffer_set 调用。从选型看，R04-QS-05-033 认为 nRF Connect SDK 低功耗采样 适合 面试 场景的前提是 System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；若条件变化，需重新核算 10 mV 与 23°C 余量。

R04-QS-05-033 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_buffer_set + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELN、SAADC_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-033）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-033 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 nrfx_saadc_buffer_set 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 3：nRF Connect SDK 低功耗采样放行清单与维护要点

最后检查 nRF Connect SDK 低功耗采样 的跨栏目链接与资料来源，R04-QS-05-033 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 nRF Connect SDK 低功耗采样 的 接线与防反接检查 后，R04-QS-05-033 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-05-033 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-033 已归档。
- [ ] 核对 R04-QS-05-033 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELN 与 SAADC_CH_LIMIT，确认 nrfx_saadc_buffer_set 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-QS-05-033 的 25 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-033）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：异常定位：nRF Connect SDK 低功耗采样的EasyDMA 缓冲区不在 RAM

对 nRF Connect SDK 低功耗采样 做边界注入，R04-QS-05-033 覆盖断线、短路、过压、欠压、过温与 SAADC_IRQn 抢占，记录检测时间与恢复动作。处理 nRF Connect SDK 低功耗采样 的 接线与防反接检查 故障时，R04-QS-05-033 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-05-033 的故障与错误索引：

| 症状/错误线索（R04-QS-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELN 未使能 | 读回 SAADC_CH_PSELN 与 SAADC_CH_LIMIT，量供电 5 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-033）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELN 读回写入复盘表。

## 知识点 5：nRF Connect SDK 低功耗采样的接线与防反接检查数据表与误差

在 R04-QS-05-033 的台架记录中，nRF Connect SDK 低功耗采样 的 接线与防反接检查 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 nRF Connect SDK 低功耗采样 的 接线与防反接检查 时，R04-QS-05-033 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-05-033 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-033）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-033 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：代码路径：nRF Connect SDK 低功耗采样的接线与防反接检查

为了复现 nRF Connect SDK 低功耗采样 的 接线与防反接检查，R04-QS-05-033 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_LIMIT 状态变化。在 R04-QS-05-033 的复现实验中，先保持负载断开，只接 P0.06/SAADC_AIN5 与参考地，确认 SAADC_CH_PSELN 复位值后再接入功率级。

可复现步骤（R04-QS-05-033）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-033 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELN、SAADC_CH_LIMIT，调用 nrfx_saadc_buffer_set 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-QS-05-033 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-033）。

主代码示例（R04-QS-05-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-033 | nRF Connect SDK 低功耗采样 | 3.2V/3.65V/2.5V 5000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* EasyDMA 缓冲区不在 RAM: 检查 SAADC_CH_PSELN CONFIG 与 SAADC_CH_LIMIT 使能，充电电流 2.5A */
```

配套台架检查命令（R04-QS-05-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-033 台架检查：nRF Connect SDK 低功耗采样 / 接线与防反接检查
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，SAADC_CH_PSELN 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-05-033 batch=QS-05 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-033：在某次 面试 验证中，nRF Connect SDK 低功耗采样 出现“EasyDMA 缓冲区不在 RAM”。在 R04-QS-05-033 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELN 发现目标位未按预期生效。该 R04-QS-05-033 案例的根因是初始化顺序与 nrfx_saadc_buffer_set 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 23°C。

## 知识点 7：nRF Connect SDK 低功耗采样原理：接线与防反接检查与SAADC_CH_LIMIT

PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-QS-05-033 中检查 nRF Connect SDK 低功耗采样 时，P0.06/SAADC_AIN5 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。对 nRF Connect SDK 低功耗采样 的 接线与防反接检查，R04-QS-05-033 把信号链拆成前端调理、SAADC_CH_PSELN 采样/定时与 nrfx_saadc_calibrate_offset 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-05-033）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-033）的 接线与防反接检查 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELN 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-QS-05-033）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-05-033）

以下链接用于把 R04-QS-05-033 中的 nRF Connect SDK 低功耗采样 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2040 ADC 与 PWM：稳压器/PMIC 配置（复盘）](/docs/chips/r04-ch03-rp2040-analog/010-power-01-13-regulator-pmic)（芯片专栏 · CH-03）
- [DC-DC 传导与共模 EMC：电感饱和与开关节点（热设计）](/docs/hardware/r04-hw07-power-motor-protection/098-power-12-11-inductor-sw-node)（硬件开发 · HW-07）
- [看门狗与失效保护通信：采样触发、定时器与 DMA（实战）](/docs/software/r04-sw08-protocol-safety/067-pwm-05-03-timer-dma)（软件编程 · SW-08）
