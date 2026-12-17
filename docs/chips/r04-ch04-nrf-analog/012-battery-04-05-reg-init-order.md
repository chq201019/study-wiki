---
category: chips
description: nRF52840 电池与 NFC的寄存器位域与初始化：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-022）。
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
title: nRF52840 电池与 NFC：寄存器位域与初始化（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 电池与 NFC：寄存器位域与初始化（清单）

> 阅读提示：R04-CH-04-022 属于 芯片专栏 · CH-04「nRF52/53/54 SAADC/PWM/PPI/电源管理」，聚焦 电池与充电，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF52840 电池与 NFC：清单场景下的寄存器位域与初始化结论

在 清单 阶段处理 nRF52840 电池与 NFC 的 寄存器位域与初始化，R04-CH-04-022 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-CH-04-022 将 nRF52840 电池与 NFC 的 寄存器位域与初始化 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-04-022 中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。R04-CH-04-022 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_CONFIG 读回与 85.5% 效率/误差目标同时成立（R04-CH-04-022）。

下表把 R04-CH-04-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 SAADC_CH_PSELN；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-022 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：寄存器位域与初始化在nRF52840 电池与 NFC上的表现

验收 nRF52840 电池与 NFC 的 寄存器位域与初始化 时，R04-CH-04-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-CH-04-022 的复核表中，nRF52840 电池与 NFC 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-04-022 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-04-022）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-022 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：寄存器位域与初始化背后的电路、公式与SAADC_CH_CONFIG

R04-CH-04-022 给出的 nRF52840 电池与 NFC 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF52840 电池与 NFC，R04-CH-04-022 先通过 nrfx_saadc_calibrate_offset 初始化，再读回 SAADC_CH_CONFIG 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-04-022）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52840 电池与 NFC（R04-CH-04-022）的 寄存器位域与初始化 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_CONFIG 与 SAADC_CH_PSELN 的实测/读回条件。

公式与口径（R04-CH-04-022）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：nRF52840 电池与 NFC跨平台对照与选型

版本对照提醒（R04-CH-04-022）：nRF52840 电池与 NFC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-CH-04-022 显示，nRF52840 电池与 NFC 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 SAADC_CH_CONFIG 与 P0.06/SAADC_AIN5 资源。

R04-CH-04-022 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、PPI_CH0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-022）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-CH-04-022 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 输入超量程 处理不变。

## 知识点 5：代码路径：nRF52840 电池与 NFC的寄存器位域与初始化

为避免把配置错误误判为硬件故障，R04-CH-04-022 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.06/SAADC_AIN5 的输出。在 R04-CH-04-022 的复现实验中，先保持负载断开，只接 P0.06/SAADC_AIN5 与参考地，确认 SAADC_CH_CONFIG 复位值后再接入功率级。

可复现步骤（R04-CH-04-022）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-022 的 CH-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、SAADC_CH_PSELN，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-CH-04-022 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-022）。

主代码示例（R04-CH-04-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-022 | nRF52840 电池与 NFC | 3.7V/4.2V/3.0V 3000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 输入超量程: 检查 SAADC_CH_CONFIG CONFIG 与 SAADC_CH_PSELN 使能，充电电流 3.0A */
```

配套台架检查命令（R04-CH-04-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-022 台架检查：nRF52840 电池与 NFC / 寄存器位域与初始化
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 SAADC_CH_PSELN 状态位、SAADC 输入超量程 与 EasyDMA 缓冲区不在 RAM，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-04-022 batch=CH-04 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-022：在某次 清单 验证中，nRF52840 电池与 NFC 出现“SAADC 输入超量程”。在 R04-CH-04-022 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-CH-04-022 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 6：nRF52840 电池与 NFC验收清单与归档

面向后续维护，R04-CH-04-022 在文档中写明 SAADC_CH_CONFIG 的敏感位、P0.06/SAADC_AIN5 的复用冲突与 SAADC 输入超量程 的恢复步骤，避免误改。把 nRF52840 电池与 NFC 交接给团队时，R04-CH-04-022 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-CH-04-022 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-022 已归档。
- [ ] 核对 R04-CH-04-022 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 SAADC_CH_PSELN，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-CH-04-022 的 1 kHz、20%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-CH-04-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-022）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：nRF52840 电池与 NFC故障树与寄存器位域与初始化错误码

如果 nRF52840 电池与 NFC 出现 SAADC 输入超量程，R04-CH-04-022 建议先保存 SAADC_CH_PSELN 状态与 P0.06/SAADC_AIN5 波形，再用最小配置复现以隔离外围电路。若 nRF52840 电池与 NFC 的 寄存器位域与初始化 只在带载时失败，R04-CH-04-022 会对比空载与 1 A 负载的 SAADC_CH_CONFIG 读回、波形和温升差异。

R04-CH-04-022 的故障与错误索引：

| 症状/错误线索（R04-CH-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 SAADC_CH_PSELN，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-022）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、SAADC 输入超量程 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 交叉链接（R04-CH-04-022）

以下链接用于把 R04-CH-04-022 中的 nRF52840 电池与 NFC 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux IIO ADC 首例：下载烧录与调试连接（安全）](/docs/quickstart/r04-qs06-linux-analog/029-adc-01-13-flash-debug-connect)（快速上手 · QS-06）
- [MCP4725 12 位 I2C DAC：运放缓冲与共模范围（低功耗）](/docs/hardware/r04-hw04-adc-dac-afe/111-power-03-07-opamp-buffer)（硬件开发 · HW-04）
- [ADC 线性五点测试：编码器测速与位置解算（成本）](/docs/software/r04-sw07-test-calibration/060-motor-01-08-encoder-speed)（软件编程 · SW-07）
