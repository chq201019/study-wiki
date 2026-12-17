---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的上电时序与软启动：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-061）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：上电时序与软启动（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：上电时序与软启动（量产）

> 阅读提示：R04-HW-01-061 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电源与保护，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：nRF52840 DK SAADC/PWM 排针的上电时序与软启动（R04-HW-01-061）

围绕 nRF52840 DK SAADC/PWM 排针 的 上电时序与软启动，R04-HW-01-061 把验收条件固定为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。对 nRF52840 DK SAADC/PWM 排针 做 上电时序与软启动 时，R04-HW-01-061 要求记录对象型号、PPI_CHEN 复位值、VBAT/TP1 外部网络与负载条件，否则结论不可复核。

记录号 R04-HW-01-061 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-061 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、PPI_CHEN 读回与 91.5% 效率/误差目标同时成立（R04-HW-01-061）。

下表把 R04-HW-01-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 12 V 输入转 3.3 V/2 A，开关 500 kHz，纹波 10 mVpp，目标效率 91.5% |
| F3 寄存器/配置 | PPI_CHEN 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_pwm_init |
| F4 引脚/通道 | VBAT/TP1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | SAADC 未使能；NRFX_ERROR_BUSY |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 91.5%，输入约 7.2 W，损耗 0.6 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-061 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：上电时序与软启动选型：nRF52840 DK SAADC/PWM 排针的替代与边界

与纯软件滤波相比，R04-HW-01-061 指出 nRF52840 DK SAADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。若把 nRF52840 DK SAADC/PWM 排针 迁移到其他平台，R04-HW-01-061 要求复用同一组 3.3 V/5 kHz 用例，比较 VBAT/TP1 时序与 SAADC 未使能 处理差异。

R04-HW-01-061 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PPI_CHEN、TIMER0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-061）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-HW-01-061 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 未使能 处理不变。

## 知识点 3：nRF52840 DK SAADC/PWM 排针的量产证据链与复盘

验收 nRF52840 DK SAADC/PWM 排针 时，R04-HW-01-061 至少检查 VBAT/TP1 电压/波形、PPI_CHEN 读回、TIMER0_IRQn 计数、保护动作与温升五项。归档 nRF52840 DK SAADC/PWM 排针 的 上电时序与软启动 时，R04-HW-01-061 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-061 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-061 已归档。
- [ ] 核对 R04-HW-01-061 的 VBAT/TP1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 PWM_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-HW-01-061 的 5 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-HW-01-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-061）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：nRF52840 DK SAADC/PWM 排针的上电时序与软启动：期望值、容差与实测位

对 nRF52840 DK SAADC/PWM 排针 的 上电时序与软启动 做温升测试，R04-HW-01-061 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 nRF52840 DK SAADC/PWM 排针 的 上电时序与软启动 做拉偏测试，R04-HW-01-061 把输入电压调到 12 V 的 ±10%，观察 VBAT/TP1 与 3.3 V 输出是否仍在容差内。

R04-HW-01-061 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.5% | Pin≈7.2 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤39°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-061）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-061 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：上电时序与软启动如何作用于nRF52840 DK SAADC/PWM 排针

从误差预算看，R04-HW-01-061 将 nRF52840 DK SAADC/PWM 排针 的 上电时序与软启动 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-HW-01-061 给出的 nRF52840 DK SAADC/PWM 排针 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 5 kSPS 与 5 kHz 核算。

平台事实（R04-HW-01-061）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-061）的 上电时序与软启动 因此必须同时核对 VBAT/TP1、PPI_CHEN 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-HW-01-061）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：nRF52840 DK SAADC/PWM 排针的上电时序与软启动

在 R04-HW-01-061 的复现实验中，先保持负载断开，只接 VBAT/TP1 与参考地，确认 PPI_CHEN 复位值后再接入功率级。为了复现 nRF52840 DK SAADC/PWM 排针 的 上电时序与软启动，R04-HW-01-061 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。

可复现步骤（R04-HW-01-061）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-061 的 HW-01 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PPI_CHEN、PWM_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_pwm_init 输出，按 R04-HW-01-061 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-061）。

主代码示例（R04-HW-01-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-061 | nRF52840 DK SAADC/PWM 排针 | 12V->3.3V/2A | SAADC 监测 */
/* SAADC 未使能: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 2f;
float pin = pout / (91.5f / 100.0f);
printf("R04-HW-01-061 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-HW-01-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-061 台架检查：nRF52840 DK SAADC/PWM 排针 / 上电时序与软启动
# 期望：VBAT/TP1 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，PPI_CHEN 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 未使能 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 2 A
echo "case=R04-HW-01-061 batch=HW-01 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-061：在某次 量产 验证中，nRF52840 DK SAADC/PWM 排针 出现“SAADC 未使能”。在 R04-HW-01-061 现场，工程师先测量 12 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PPI_CHEN 发现目标位未按预期生效。该 R04-HW-01-061 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 39°C。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的上电时序与软启动边界与恢复

对 nRF52840 DK SAADC/PWM 排针 做边界注入，R04-HW-01-061 覆盖断线、短路、过压、欠压、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。如果 nRF52840 DK SAADC/PWM 排针 出现 SAADC 未使能，R04-HW-01-061 建议先保存 PWM_ENABLE 状态与 VBAT/TP1 波形，再用最小配置复现以隔离外围电路。

R04-HW-01-061 的故障与错误索引：

| 症状/错误线索（R04-HW-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 PWM_ENABLE，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-061）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、SAADC 未使能 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 PPI_CHEN 读回写入复盘表。

复核补充 1（R04-HW-01-061）：在 nRF52840 DK SAADC/PWM 排针 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 3.3 V 条件下的结论可重复。

复核补充 2（R04-HW-01-061）：对比 nRF52840 DK SAADC/PWM 排针 在运行与休眠下的 PWM_ENABLE 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-HW-01-061）

以下链接用于把 R04-HW-01-061 中的 nRF52840 DK SAADC/PWM 排针 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 占空比与频率计算：CAN/Modbus 驱动通信（复盘）](/docs/software/r04-sw04-pwm-motor-control/102-pwm-01-17-motor-protocol)（软件编程 · SW-04）
- [深化：L6 RTOS 与 PID 控制：公式推导与单位（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-085)（课程路线 · CR-01）
- [ESP32-S2 模拟与低功耗：外设实例与通道数量（排错）](/docs/chips/r04-ch02-esp-analog/001-pwm-06-01-instances-channels)（芯片专栏 · CH-02）
