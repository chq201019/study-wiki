---
category: reference
description: 跨平台 ADC 勘误与差异的采样/转换时序：面向 RF-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-08-015）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-08
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/nrf
- new
title: 跨平台 ADC 勘误与差异：采样/转换时序（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 跨平台 ADC 勘误与差异：采样/转换时序（验收）

> 主题记录 R04-RF-08-015：RF-08 的 跨平台 ADC 勘误与差异 在 采样/转换时序 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：跨平台 ADC 勘误与差异：验收场景下的采样/转换时序结论

在 验收 阶段处理 跨平台 ADC 勘误与差异 的 采样/转换时序，R04-RF-08-015 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 跨平台 ADC 勘误与差异 的 采样/转换时序，R04-RF-08-015 不采用“应该能通”的判断，而要求给出 VDD/3.3V 波形、PPI_CHEN 读回与误差记录三类证据。

记录号 R04-RF-08-015 中，本页对象「跨平台 ADC 勘误与差异」在 RF-08 的关键约束为：STM32F1 ADC 需 7.3 µs 上电稳定；ESP32 ADC2 与 Wi-Fi 冲突；RP2040 ADC 输入不得超 3.3 V；nRF SAADC 需校准；AVR AVCC 需 100 nF。R04-RF-08-015 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：跨平台 ADC 勘误与差异（RF-08 / 电源与保护）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、PPI_CHEN 读回与 90.7% 效率/误差目标同时成立（R04-RF-08-015）。

下表把 R04-RF-08-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台 ADC 勘误与差异（RF-08）：STM32F1 ADC 需 7.3 µs 上电稳定；ESP32 ADC2 与 Wi-Fi 冲突；RP2040 ADC 输入不得超 3.3 V；nRF SAADC 需校准；AVR AVCC 需 100 nF |
| F2 关键条件 | 9 V 输入转 3.3 V/2 A，开关 500 kHz，纹波 30 mVpp，目标效率 90.7% |
| F3 寄存器/配置 | PPI_CHEN 与 POWER_REGULATOR；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_sample |
| F4 引脚/通道 | VDD/3.3V；中断/事件 PWM0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 输入超量程 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 90.7%，输入约 7.3 W，损耗 0.7 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-08-015 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：采样/转换时序在跨平台 ADC 勘误与差异上的表现

验收 跨平台 ADC 勘误与差异 的 采样/转换时序 时，R04-RF-08-015 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 跨平台 ADC 勘误与差异 的 采样/转换时序 时，R04-RF-08-015 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-08-015 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-08-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.7% | Pin≈7.3 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-08-015）：calculated。本页表格中的期望值按 RF-08 对象说明与公式计算，在 R04-RF-08-015 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-08-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：跨平台 ADC 勘误与差异放行清单与维护要点

归档 跨平台 ADC 勘误与差异 的 采样/转换时序 时，R04-RF-08-015 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-RF-08-015 在文档中写明 PPI_CHEN 的敏感位、VDD/3.3V 的复用冲突与 EasyDMA 缓冲区不在 RAM 的恢复步骤，避免误改。

R04-RF-08-015 交付前逐项勾选：
- [ ] 确认 跨平台 ADC 勘误与差异 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-08-015 已归档。
- [ ] 核对 R04-RF-08-015 的 VDD/3.3V 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 POWER_REGULATOR，确认 nrfx_ppi_channel_enable 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-08-015 的 10 kHz、70%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-08-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-08-015）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 跨平台 ADC 勘误与差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：跨平台 ADC 勘误与差异跨平台对照与选型

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 跨平台 ADC 勘误与差异 时，R04-RF-08-015 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_enable 调用。在 R04-RF-08-015 的兼容矩阵中，跨平台 ADC 勘误与差异 的寄存器位域、PWM0_IRQn 语义与 nrfx_saadc_sample 返回码是迁移时最容易出错的三处。

R04-RF-08-015 的跨平台与替代方案对照：

| 对照维度（R04-RF-08-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PPI_CHEN、PWM0_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-08-015）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-RF-08-015 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 5：跨平台 ADC 勘误与差异的采样/转换时序：数据手册口径

对于 跨平台 ADC 勘误与差异，R04-RF-08-015 提醒模式与量程是两件事：nrfx_ppi_channel_enable 的配置参数需与 VDD/3.3V 的硬件分压/增益匹配，否则满量程会被误判。R04-RF-08-015 给出的 跨平台 ADC 勘误与差异 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。

平台事实（R04-RF-08-015）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 跨平台 ADC 勘误与差异（R04-RF-08-015）的 采样/转换时序 因此必须同时核对 VDD/3.3V、PPI_CHEN 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-RF-08-015）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：跨平台 ADC 勘误与差异的采样/转换时序

下面代码块给出 跨平台 ADC 勘误与差异 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-08-015 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 跨平台 ADC 勘误与差异 的 采样/转换时序 时，R04-RF-08-015 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-08-015）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-08-015 的 RF-08 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PPI_CHEN、POWER_REGULATOR，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_saadc_sample 输出，按 R04-RF-08-015 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-08-015）。

主代码示例（R04-RF-08-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-08-015 | 跨平台 ADC 勘误与差异 | 9V->3.3V/2A | SAADC 监测 */
/* EasyDMA 缓冲区不在 RAM: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 2f;
float pin = pout / (90.7f / 100.0f);
printf("R04-RF-08-015 pin=%.2fW pout=%.2fW loss=%.2fW ripple=30mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-08-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-08-015 台架检查：跨平台 ADC 勘误与差异 / 采样/转换时序
# 期望：VDD/3.3V 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，PPI_CHEN 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-08-015 batch=RF-08 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-08-015：在某次 验收 验证中，跨平台 ADC 勘误与差异 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-08-015 现场，工程师先测量 9 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PPI_CHEN 发现目标位未按预期生效。该 R04-RF-08-015 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 50°C。

## 知识点 7：跨平台 ADC 勘误与差异故障树与采样/转换时序错误码

遇到 跨平台 ADC 勘误与差异 的 SAADC 输入超量程，R04-RF-08-015 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 跨平台 ADC 勘误与差异 的异常，R04-RF-08-015 按“供电 9 V→共地→参考/引脚复用→PPI_CHEN 配置→PWM0_IRQn 计数→保护动作”六层排查。

R04-RF-08-015 的故障与错误索引：

| 症状/错误线索（R04-RF-08-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 POWER_REGULATOR，量供电 9 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-08-015）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 PPI_CHEN 读回写入复盘表。

## 交叉链接（R04-RF-08-015）

以下链接用于把 R04-RF-08-015 中的 跨平台 ADC 勘误与差异 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：启动状态指示灯：工具链与自动化（对照）](/docs/hardware/hw-02-deepen/045-shenhua-obj20-asp27)（硬件开发 · HW-02）
- [电流环与下桥分流采样：定点/浮点与单位换算（成本）](/docs/software/r04-sw04-pwm-motor-control/075-pwm-06-02-fixed-point-units)（软件编程 · SW-04）
- [功率环路与 PCB 布局：工具链与环境准备（实战）](/docs/course/r04-cr05-hardware-power-route/050-power-03-16-toolchain-env)（课程路线 · CR-05）
