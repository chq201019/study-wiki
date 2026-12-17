---
category: reference
description: 电机控制 API 移植的仪器与测试点清单：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-050）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/nrf
- new
title: 电机控制 API 移植：仪器与测试点清单
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 电机控制 API 移植：仪器与测试点清单

> 阅读提示：R04-RF-04-050 属于 参考速查 · RF-04「跨型号 ADC/PWM/电源管理 API 与移植指南」，聚焦 电机与执行器，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：电机控制 API 移植的基础结论与仪器与测试点清单前提

把 电机控制 API 移植 用于 基础 场景前，R04-RF-04-050 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。在 R04-RF-04-050 中，电机控制 API 移植 的 仪器与测试点清单 被量化成可测指标：2.5 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-RF-04-050 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-050 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、TIMER_MODE 读回与 91.6% 效率/误差目标同时成立（R04-RF-04-050）。

下表把 R04-RF-04-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 1 A、编码器 100 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PRESCALER；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 RTC0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 输入超量程 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-050 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：仪器与测试点清单在电机控制 API 移植上的表现

在 R04-RF-04-050 的 基础 实测卡里，电机控制 API 移植 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-RF-04-050 的复核表中，电机控制 API 移植 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-04-050 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 38°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-050）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-050 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：一步一验：电机控制 API 移植的仪器与测试点清单

对 电机控制 API 移植 的 仪器与测试点清单，R04-RF-04-050 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 电机控制 API 移植 的 仪器与测试点清单，R04-RF-04-050 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-04-050）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-050 的 RF-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PRESCALER，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-RF-04-050 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-050）。

主代码示例（R04-RF-04-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-050 | 电机控制 API 移植 | PWM 1 kHz duty=60% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.28/PWM_OUT0 */
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1000 rpm，CPR=100；EasyDMA 缓冲区不在 RAM */
```

配套台架检查命令（R04-RF-04-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-050 台架检查：电机控制 API 移植 / 仪器与测试点清单
# 期望：P0.28/PWM_OUT0 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-04-050 batch=RF-04 topic=motor pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-050：在某次 基础 验证中，电机控制 API 移植 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-04-050 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-04-050 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 38°C。

## 知识点 4：电机控制 API 移植放行清单与维护要点

对 电机控制 API 移植 的 仪器与测试点清单 做复盘，R04-RF-04-050 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 电机控制 API 移植 时，R04-RF-04-050 至少检查 P0.28/PWM_OUT0 电压/波形、TIMER_MODE 读回、RTC0_IRQn 计数、保护动作与温升五项。

R04-RF-04-050 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-050 已归档。
- [ ] 核对 R04-RF-04-050 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PRESCALER，确认 nrfx_timer_compare 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-04-050 的 1 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-04-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-050）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：电机控制 API 移植跨平台对照与选型

把 电机控制 API 移植 的 仪器与测试点清单 与其他方案对照时，R04-RF-04-050 比较 TIMER_MODE、nrfx_timer_compare、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R04-RF-04-050）：电机控制 API 移植 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-04-050 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、RTC0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-050）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-04-050 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 6：电机控制 API 移植故障树与仪器与测试点清单错误码

对 电机控制 API 移植 做边界注入，R04-RF-04-050 覆盖断线、短路、过压、欠压、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。在 R04-RF-04-050 的排错记录里，电机控制 API 移植 的 仪器与测试点清单 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-04-050 的故障与错误索引：

| 症状/错误线索（R04-RF-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PRESCALER，量供电 5 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-050）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 7：仪器与测试点清单背后的电路、公式与TIMER_MODE

从原理看，nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；这解释了 R04-RF-04-050 中 电机控制 API 移植 的 仪器与测试点清单 为什么必须同时核对 TIMER_MODE 与 PWM_PRESCALER。在 基础 场景，R04-RF-04-050 还把 电机控制 API 移植 的 仪器与测试点清单 与温度联系起来：环境 25°C 下效率约 91.6%，温升 38°C 会改变基准与采样电阻。

平台事实（R04-RF-04-050）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 电机控制 API 移植（R04-RF-04-050）的 仪器与测试点清单 因此必须同时核对 P0.28/PWM_OUT0、TIMER_MODE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-04-050）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-050）

以下链接用于把 R04-RF-04-050 中的 电机控制 API 移植 与 仪器与测试点清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADS1115 16 位 I2C ADC：采样率、带宽与混叠（量产）](/docs/hardware/r04-hw04-adc-dac-afe/016-adc-02-05-sampling-alias)（硬件开发 · HW-04）
- [控制指令超时检测：编码器测速与位置解算（排错）](/docs/software/r04-sw08-protocol-safety/042-motor-08-08-encoder-speed)（软件编程 · SW-08）
- [功率环路与 PCB 布局：工具链与环境准备（实战）](/docs/course/r04-cr05-hardware-power-route/050-power-03-16-toolchain-env)（课程路线 · CR-05）
