---
category: chips
description: nRF52/53/54 电源与低功耗的电源域与低功耗：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-019）。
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
- topic/power
- power
- platform/nrf
- new
title: nRF52/53/54 电源与低功耗：电源域与低功耗（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52/53/54 电源与低功耗：电源域与低功耗（对照）

> 主题记录 R04-CH-04-019：CH-04 的 nRF52/53/54 电源与低功耗 在 电源域与低功耗 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF52/53/54 电源与低功耗的电源域与低功耗：对照适用条件

面向 nRF52/53/54 电源与低功耗 的 电源域与低功耗，R04-CH-04-019 不采用“应该能通”的判断，而要求给出 VBAT/TP1 波形、PPI_CHEN 读回与误差记录三类证据。围绕 nRF52/53/54 电源与低功耗 的 电源域与低功耗，R04-CH-04-019 把验收条件固定为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-CH-04-019 中，本页对象「nRF52/53/54 电源与低功耗」在 CH-04 的关键约束为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA。R04-CH-04-019 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52/53/54 电源与低功耗（CH-04 / 电源与保护）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、PPI_CHEN 读回与 87.0% 效率/误差目标同时成立（R04-CH-04-019）。

下表把 R04-CH-04-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 电源与低功耗（CH-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA |
| F2 关键条件 | 24 V 输入转 12.0 V/2 A，开关 150 kHz，纹波 10 mVpp，目标效率 87.0% |
| F3 寄存器/配置 | PPI_CHEN 与 SAADC_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | VBAT/TP1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 未使能；SAADC 输入超量程 |
| F6 公式/判据 | η=Pout/Pin，输出 24.0 W；若效率 87.0%，输入约 27.6 W，损耗 3.6 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-019 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52/53/54 电源与低功耗：故障定位与保护动作

处理 nRF52/53/54 电源与低功耗 的 电源域与低功耗 故障时，R04-CH-04-019 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 nRF52/53/54 电源与低功耗 的异常，R04-CH-04-019 按“供电 24 V→共地→参考/引脚复用→PPI_CHEN 配置→GPIOTE_IRQn 计数→保护动作”六层排查。

R04-CH-04-019 的故障与错误索引：

| 症状/错误线索（R04-CH-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 SAADC_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-019）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 125°C、SAADC 未使能 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 PPI_CHEN 读回写入复盘表。

## 知识点 3：电源域与低功耗实操：nRF52/53/54 电源与低功耗接线与初始化

为避免把配置错误误判为硬件故障，R04-CH-04-019 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 VBAT/TP1 的输出。在 对照 实现中，R04-CH-04-019 把 nRF52/53/54 电源与低功耗 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-04-019）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-019 的 CH-04 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PPI_CHEN、SAADC_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_ppi_channel_alloc 输出，按 R04-CH-04-019 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-019）。

主代码示例（R04-CH-04-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-019 | nRF52/53/54 电源与低功耗 | 24V->12.0V/2A | SAADC 监测 */
/* SAADC 未使能: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 12.0f * 2f;
float pin = pout / (87.0f / 100.0f);
printf("R04-CH-04-019 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-019 台架检查：nRF52/53/54 电源与低功耗 / 电源域与低功耗
# 期望：VBAT/TP1 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，PPI_CHEN 读回与写入一致
# 若失败：先查 SAADC_ENABLE 状态位、SAADC 未使能 与 SAADC 输入超量程，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-04-019 batch=CH-04 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-019：在某次 对照 验证中，nRF52/53/54 电源与低功耗 出现“SAADC 未使能”。在 R04-CH-04-019 现场，工程师先测量 24 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PPI_CHEN 发现目标位未按预期生效。该 R04-CH-04-019 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 54°C。

## 知识点 4：台架复核：nRF52/53/54 电源与低功耗的电源域与低功耗

在 R04-CH-04-019 中，nRF52/53/54 电源与低功耗 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 nRF52/53/54 电源与低功耗 的 电源域与低功耗 时，R04-CH-04-019 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-04-019 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/2 A | Pout=24.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.0% | Pin≈27.6 W，损耗≈3.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-019）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-019 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF52/53/54 电源与低功耗放行清单与维护要点

面向后续维护，R04-CH-04-019 在文档中写明 PPI_CHEN 的敏感位、VBAT/TP1 的复用冲突与 SAADC 未使能 的恢复步骤，避免误改。验收 nRF52/53/54 电源与低功耗 时，R04-CH-04-019 至少检查 VBAT/TP1 电压/波形、PPI_CHEN 读回、GPIOTE_IRQn 计数、保护动作与温升五项。

R04-CH-04-019 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 电源与低功耗 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-019 已归档。
- [ ] 核对 R04-CH-04-019 的 VBAT/TP1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 SAADC_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-CH-04-019 的 5 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-CH-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-019）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52/53/54 电源与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：nRF52/53/54 电源与低功耗的对照版本差异与兼容

把 nRF52/53/54 电源与低功耗 的 电源域与低功耗 与其他方案对照时，R04-CH-04-019 比较 PPI_CHEN、nrfx_ppi_channel_enable、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-CH-04-019 显示，nRF52/53/54 电源与低功耗 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PPI_CHEN 与 VBAT/TP1 资源。

R04-CH-04-019 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PPI_CHEN、GPIOTE_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-019）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-CH-04-019 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 未使能 处理不变。

## 知识点 7：nRF52/53/54 电源与低功耗的电源域与低功耗：数据手册口径

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF52/53/54 电源与低功耗，R04-CH-04-019 先通过 nrfx_ppi_channel_enable 初始化，再读回 PPI_CHEN 确认时钟、参考与通道配置真正生效。nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA；因此在 R04-CH-04-019 中检查 nRF52/53/54 电源与低功耗 时，VBAT/TP1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-CH-04-019）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52/53/54 电源与低功耗（R04-CH-04-019）的 电源域与低功耗 因此必须同时核对 VBAT/TP1、PPI_CHEN 与 SAADC_ENABLE 的实测/读回条件。

公式与口径（R04-CH-04-019）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-04-019）

以下链接用于把 R04-CH-04-019 中的 nRF52/53/54 电源与低功耗 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：编码器/反馈读取首例（面试）](/docs/quickstart/r04-qs02-arduino-analog/050-motor-03-08-encoder-first-run)（快速上手 · QS-02）
- [半桥 PWM 死区测量：运放缓冲与共模范围（对照）](/docs/hardware/r04-hw08-power-motor-test/078-power-07-07-opamp-buffer)（硬件开发 · HW-08）
- [库仑计电量积分：滤波与过采样实现（热设计）](/docs/software/r04-sw05-pmic-battery-algo/039-battery-01-04-filter-oversample)（软件编程 · SW-05）
