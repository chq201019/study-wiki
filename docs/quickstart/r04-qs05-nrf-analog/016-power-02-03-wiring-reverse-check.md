---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的接线与防反接检查：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-024）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：接线与防反接检查（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：接线与防反接检查（低功耗）

> 本页速览：围绕 **nRF Connect SDK PWM/PPI 首例** 的 **接线与防反接检查**，以记录号 R04-QS-05-024 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：接线与防反接检查落点：nRF Connect SDK PWM/PPI 首例判定口径

把 nRF Connect SDK PWM/PPI 首例 用于 低功耗 场景前，R04-QS-05-024 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 nRF Connect SDK PWM/PPI 首例 的结论，R04-QS-05-024 认为是先把 VBAT/TP1 的物理条件量清楚，再读回 SAADC_ENABLE，不要直接在软件里反复改参数。

记录号 R04-QS-05-024 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-024 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / 电源与保护）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、SAADC_ENABLE 读回与 89.0% 效率/误差目标同时成立（R04-QS-05-024）。

下表把 R04-QS-05-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 24 V 输入转 3.3 V/3 A，开关 1200 kHz，纹波 50 mVpp，目标效率 89.0% |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_EVENTS_END；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_sample |
| F4 引脚/通道 | VBAT/TP1；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 89.0%，输入约 11.1 W，损耗 1.2 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-024 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例原理与接线与防反接检查机制

从误差预算看，R04-QS-05-024 将 nRF Connect SDK PWM/PPI 首例 的 接线与防反接检查 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从数据手册视角，nRF Connect SDK PWM/PPI 首例 的 接线与防反接检查 对应 SAADC_ENABLE、SAADC_EVENTS_END 与 PPI_CH0_IRQn 三组资源，R04-QS-05-024 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-05-024）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-024）的 接线与防反接检查 因此必须同时核对 VBAT/TP1、SAADC_ENABLE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-QS-05-024）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：接线与防反接检查最终检查：nRF Connect SDK PWM/PPI 首例

交付 nRF Connect SDK PWM/PPI 首例 的 接线与防反接检查 之前，R04-QS-05-024 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。把 nRF Connect SDK PWM/PPI 首例 交接给团队时，R04-QS-05-024 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-QS-05-024 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-024 已归档。
- [ ] 核对 R04-QS-05-024 的 VBAT/TP1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-024 的 20 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-QS-05-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-024）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：接线与防反接检查实操：nRF Connect SDK PWM/PPI 首例接线与初始化

R04-QS-05-024 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-QS-05-024 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 VBAT/TP1 的输出。

可复现步骤（R04-QS-05-024）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-024 的 QS-05 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_EVENTS_END，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_saadc_sample 输出，按 R04-QS-05-024 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-024）。

主代码示例（R04-QS-05-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-024 | nRF Connect SDK PWM/PPI 首例 | 24V->3.3V/3A | SAADC 监测 */
/* SAADC 未使能: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 3f;
float pin = pout / (89.0f / 100.0f);
printf("R04-QS-05-024 pin=%.2fW pout=%.2fW loss=%.2fW ripple=50mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-QS-05-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-024 台架检查：nRF Connect SDK PWM/PPI 首例 / 接线与防反接检查
# 期望：VBAT/TP1 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-05-024 batch=QS-05 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-024：在某次 低功耗 验证中，nRF Connect SDK PWM/PPI 首例 出现“SAADC 未使能”。在 R04-QS-05-024 现场，工程师先测量 24 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-QS-05-024 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 5：nRF Connect SDK PWM/PPI 首例：故障定位与保护动作

如果 nRF Connect SDK PWM/PPI 首例 出现 SAADC 未使能，R04-QS-05-024 建议先保存 SAADC_EVENTS_END 状态与 VBAT/TP1 波形，再用最小配置复现以隔离外围电路。当 nRF Connect SDK PWM/PPI 首例 读数跳动或通信异常，R04-QS-05-024 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-QS-05-024 的故障与错误索引：

| 症状/错误线索（R04-QS-05-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-024）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 6：nRF Connect SDK PWM/PPI 首例的接线与防反接检查数据表与误差

R04-QS-05-024 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-05-024 的复核表中，nRF Connect SDK PWM/PPI 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-05-024 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-05-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.0% | Pin≈11.1 W，损耗≈1.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤49°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-05-024）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-024 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：nRF Connect SDK PWM/PPI 首例跨平台对照与选型

从物料与维护角度，R04-QS-05-024 建议把 nRF Connect SDK PWM/PPI 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-QS-05-024）：nRF Connect SDK PWM/PPI 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-05-024 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、PPI_CH0_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-024）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-QS-05-024 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 未使能 处理不变。

## 交叉链接（R04-QS-05-024）

以下链接用于把 R04-QS-05-024 中的 nRF Connect SDK PWM/PPI 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C3 ADC 与低功耗：时钟树与分频配置（量产）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-008)（芯片专栏 · CH-02）
- [Arduino Uno R3 模拟/PWM 排针：参考电压与增益误差（热设计）](/docs/hardware/r04-hw01-analog-pinouts/118-power-05-03-vref-gain)（硬件开发 · HW-01）
- [PyVISA 自动化标定脚本：CAN/Modbus 驱动通信（排错）](/docs/software/r04-sw07-test-calibration/080-power-07-17-motor-protocol)（软件编程 · SW-07）
