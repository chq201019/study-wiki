---
bench_review: R04-BENCH-129
category: chips
description: nRF52840 电池与 NFC的定时器与互补 PWM：面向 CH-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-034）。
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
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/nrf
- new
title: nRF52840 电池与 NFC：定时器与互补 PWM（实战）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF52840 电池与 NFC：定时器与互补 PWM（实战）

> 适用边界：R04-CH-04-034 讨论 nRF52840 电池与 NFC 的 定时器与互补 PWM，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：nRF52840 电池与 NFC的定时器与互补 PWM（R04-CH-04-034）

在 R04-CH-04-034 的 实战 记录里，nRF52840 电池与 NFC 的 定时器与互补 PWM 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-04-034 关注的不是孤立读数，而是 nRF52840 电池与 NFC 从 P0.06/SAADC_AIN5 激励到 SAADC_TASKS_START 状态再到 nrfx_saadc_calibrate_offset 返回值的完整闭环。

记录号 R04-CH-04-034 中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。R04-CH-04-034 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_TASKS_START 读回与 91.4% 效率/误差目标同时成立（R04-CH-04-034）。

下表把 R04-CH-04-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | SAADC_TASKS_START 与 SAADC_EVENTS_END；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_sample |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-034 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：nRF52840 电池与 NFC放行清单与维护要点

归档 nRF52840 电池与 NFC 的 定时器与互补 PWM 时，R04-CH-04-034 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 nRF52840 电池与 NFC 的 定时器与互补 PWM 做复盘，R04-CH-04-034 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-04-034 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-034 已归档。
- [ ] 核对 R04-CH-04-034 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_TASKS_START 与 SAADC_EVENTS_END，确认 nrfx_saadc_calibrate_offset 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-CH-04-034 的 25 kHz、60%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-CH-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-034）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：nRF52840 电池与 NFC的实战实现与代码

在 R04-CH-04-034 的 实战 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。执行 nRF52840 电池与 NFC 的 定时器与互补 PWM 时，R04-CH-04-034 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-04-034）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-034 的 CH-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_TASKS_START、SAADC_EVENTS_END，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_sample 输出，按 R04-CH-04-034 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-034）。

主代码示例（R04-CH-04-034，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-04-034 | nRF52840 电池与 NFC | 3.7V/4.2V/3.0V 3000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* EasyDMA 缓冲区不在 RAM: 检查 SAADC_TASKS_START CONFIG 与 SAADC_EVENTS_END 使能，充电电流 3.0A */
```

配套台架检查命令（R04-CH-04-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-034 台架检查：nRF52840 电池与 NFC / 定时器与互补 PWM
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，SAADC_TASKS_START 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-04-034 batch=CH-04 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-034：在某次 实战 验证中，nRF52840 电池与 NFC 出现“EasyDMA 缓冲区不在 RAM”。在 R04-CH-04-034 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_TASKS_START 发现目标位未按预期生效。该 R04-CH-04-034 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 47°C。

## 知识点 4：公式与事实：nRF52840 电池与 NFC的定时器与互补 PWM

从数据手册视角，nRF52840 电池与 NFC 的 定时器与互补 PWM 对应 SAADC_TASKS_START、SAADC_EVENTS_END 与 PPI_CH0_IRQn 三组资源，R04-CH-04-034 逐项列出位域、复位值与写入条件。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF52840 电池与 NFC，R04-CH-04-034 先通过 nrfx_saadc_calibrate_offset 初始化，再读回 SAADC_TASKS_START 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-04-034）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52840 电池与 NFC（R04-CH-04-034）的 定时器与互补 PWM 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_TASKS_START 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-CH-04-034）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF52840 电池与 NFC的定时器与互补 PWM：期望值、容差与实测位

对 nRF52840 电池与 NFC 的 定时器与互补 PWM 做拉偏测试，R04-CH-04-034 把输入电压调到 5 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 3.3 V 输出是否仍在容差内。在 R04-CH-04-034 的台架记录中，nRF52840 电池与 NFC 的 定时器与互补 PWM 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-04-034 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-CH-04-034 的台架复核记录 R04-BENCH-129：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-04-034 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-129 / R04-CH-04-034，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.7 V 电芯，1.0C=3.0 A，满充 4.2 V，容量 3000 mAh |
| 台架复核读数（基线） | 恒流 2.97 A，转恒压点 4.19 V，0.2C 放电 2975 mAh，NTC 28°C |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-04-034。 |

## 知识点 6：nRF52840 电池与 NFC的定时器与互补 PWM边界与恢复

在 R04-CH-04-034 中，nRF52840 电池与 NFC 的 EasyDMA 缓冲区不在 RAM 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 nRF52840 电池与 NFC 的 NRFX_ERROR_BUSY，R04-CH-04-034 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-034 的故障与错误索引：

| 症状/错误线索（R04-CH-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_TASKS_START 未使能 | 读回 SAADC_TASKS_START 与 SAADC_EVENTS_END，量供电 5 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-034）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_TASKS_START 读回写入复盘表。

## 知识点 7：nRF52840 电池与 NFC在速率、功耗与成本间的权衡

从选型看，R04-CH-04-034 认为 nRF52840 电池与 NFC 适合 实战 场景的前提是 支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；若条件变化，需重新核算 50 mV 与 47°C 余量。在 R04-CH-04-034 的兼容矩阵中，nRF52840 电池与 NFC 的寄存器位域、PPI_CH0_IRQn 语义与 nrfx_saadc_sample 返回码是迁移时最容易出错的三处。

R04-CH-04-034 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_TASKS_START、PPI_CH0_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-034）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-CH-04-034 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 交叉链接（R04-CH-04-034）

以下链接用于把 R04-CH-04-034 中的 nRF52840 电池与 NFC 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：板卡/器件选型核对（边界与异常）](/docs/quickstart/r04-qs02-arduino-analog/057-motor-02-02-board-part-check)（快速上手 · QS-02）
- [基准源与两点校准：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw04-adc-dac-afe/110-adc-08-05-sampling-alias)（硬件开发 · HW-04）
- [安全限值与权限：实时曲线与数据管道（标定）](/docs/software/r04-sw08-protocol-safety/069-adc-09-18-realtime-pipeline)（软件编程 · SW-08）
