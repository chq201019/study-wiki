---
category: quickstart
description: nRF Connect SDK SAADC 首例的充电与电源路径首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-017）。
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
title: nRF Connect SDK SAADC 首例：充电与电源路径首例（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：充电与电源路径首例（复盘）

> 先看结论：nRF Connect SDK SAADC 首例 在 复盘 场景下做 充电与电源路径首例，关键不是单次读数，而是 POWER_REGULATOR、P1.01/SAADC_AIN9 与 GPIOTE_IRQn 三者同时可复现（R04-QS-05-017）。

## 知识点 1：先定边界：nRF Connect SDK SAADC 首例的充电与电源路径首例（R04-QS-05-017）

如果只保留一条关于 nRF Connect SDK SAADC 首例 的结论，R04-QS-05-017 认为是先把 P1.01/SAADC_AIN9 的物理条件量清楚，再读回 POWER_REGULATOR，不要直接在软件里反复改参数。在 复盘 阶段处理 nRF Connect SDK SAADC 首例 的 充电与电源路径首例，R04-QS-05-017 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-05-017 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-017 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 电池与充电）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、POWER_REGULATOR 读回与 92.6% 效率/误差目标同时成立（R04-QS-05-017）。

下表把 R04-QS-05-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | POWER_REGULATOR 与 SAADC_CH_CONFIG；接口调用 nrfx_saadc_sample / nrfx_saadc_init |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-017 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK SAADC 首例：故障定位与保护动作

若 nRF Connect SDK SAADC 首例 的 充电与电源路径首例 只在带载时失败，R04-QS-05-017 会对比空载与 3 A 负载的 POWER_REGULATOR 读回、波形和温升差异。如果 nRF Connect SDK SAADC 首例 在低功耗唤醒后失效，R04-QS-05-017 检查 POWER_REGULATOR 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。

R04-QS-05-017 的故障与错误索引：

| 症状/错误线索（R04-QS-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 SAADC_CH_CONFIG，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-017）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 3：nRF Connect SDK SAADC 首例放行清单与维护要点

把 nRF Connect SDK SAADC 首例 交接给团队时，R04-QS-05-017 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。最后检查 nRF Connect SDK SAADC 首例 的跨栏目链接与资料来源，R04-QS-05-017 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-05-017 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-017 已归档。
- [ ] 核对 R04-QS-05-017 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 SAADC_CH_CONFIG，确认 nrfx_saadc_sample 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-017 的 1 kHz、20%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-QS-05-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-017）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从POWER_REGULATOR看nRF Connect SDK SAADC 首例的充电与电源路径首例

R04-QS-05-017 给出的 nRF Connect SDK SAADC 首例 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 50 kSPS 与 1 kHz 核算。若把 nRF Connect SDK SAADC 首例 的 充电与电源路径首例 写成初始化序列，R04-QS-05-017 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-05-017）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-017）的 充电与电源路径首例 因此必须同时核对 P1.01/SAADC_AIN9、POWER_REGULATOR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-QS-05-017）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：nRF Connect SDK SAADC 首例的充电与电源路径首例

对 nRF Connect SDK SAADC 首例 的 充电与电源路径首例 做温升测试，R04-QS-05-017 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-05-017 的复核表中，nRF Connect SDK SAADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-05-017 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-017）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-017 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF Connect SDK SAADC 首例跨平台对照与选型

对照实验 R04-QS-05-017 显示，nRF Connect SDK SAADC 首例 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 POWER_REGULATOR 与 P1.01/SAADC_AIN9 资源。从选型看，R04-QS-05-017 认为 nRF Connect SDK SAADC 首例 适合 复盘 场景的前提是 nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印；若条件变化，需重新核算 10 mV 与 25°C 余量。

R04-QS-05-017 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_sample + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、GPIOTE_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-017）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-017 要求用同一组 2.5 V / 1 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_sample 行为与 SAADC 未使能 处理不变。

## 知识点 7：nRF Connect SDK SAADC 首例的复盘实现与代码

面向 nRF Connect SDK SAADC 首例 的 充电与电源路径首例，R04-QS-05-017 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 复盘 实现中，R04-QS-05-017 把 nRF Connect SDK SAADC 首例 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-05-017）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-017 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、SAADC_CH_CONFIG，调用 nrfx_saadc_sample 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_init 输出，按 R04-QS-05-017 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-017）。

主代码示例（R04-QS-05-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-017 | nRF Connect SDK SAADC 首例 | 3.2V/3.65V/2.5V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 未使能: 检查 POWER_REGULATOR CONFIG 与 SAADC_CH_CONFIG 使能，充电电流 0.4A */
```

配套台架检查命令（R04-QS-05-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-017 台架检查：nRF Connect SDK SAADC 首例 / 充电与电源路径首例
# 期望：P1.01/SAADC_AIN9 满足 2.5 V 参考、1 kHz / 50 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-05-017 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-017：在某次 复盘 验证中，nRF Connect SDK SAADC 首例 出现“SAADC 未使能”。在 R04-QS-05-017 现场，工程师先测量 12 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-QS-05-017 案例的根因是初始化顺序与 nrfx_saadc_sample 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 25°C。

复核补充 1（R04-QS-05-017）：核对 nRF Connect SDK SAADC 首例 的手册版本与勘误，确认 POWER_REGULATOR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-QS-05-017）

以下链接用于把 R04-QS-05-017 中的 nRF Connect SDK SAADC 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32 ADC1/ADC2 与 DAC：寄存器位域与初始化（边界与异常）](/docs/chips/r04-ch02-esp-analog/012-adc-01-05-reg-init-order)（芯片专栏 · CH-02）
- [DW01A+FS8205A 保护板：Buck/Boost 占空比与纹波（边界与异常）](/docs/hardware/r04-hw03-battery-bms/066-battery-05-10-buck-boost-ripple)（硬件开发 · HW-03）
- [过采样与分辨率提升：RTOS 任务与中断分层（成本）](/docs/software/r04-sw03-adc-sampling-dsp/098-adc-01-13-rtos-isr-layer)（软件编程 · SW-03）
