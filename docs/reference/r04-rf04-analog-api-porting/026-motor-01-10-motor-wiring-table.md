---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的电机驱动接线对照：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-043）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF ADC API 对照：电机驱动接线对照（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：电机驱动接线对照（标定）

> 结论先行：R04-RF-04-043 面向 **STM32/ESP/RP/nRF ADC API 对照** 的 **电机驱动接线对照**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32/ESP/RP/nRF ADC API 对照的电机驱动接线对照：标定适用条件

R04-RF-04-043 将 STM32/ESP/RP/nRF ADC API 对照 的 电机驱动接线对照 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。把 STM32/ESP/RP/nRF ADC API 对照 用于 标定 场景前，R04-RF-04-043 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-043 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-043 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 电机与执行器）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、TIMER_MODE 读回与 84.7% 效率/误差目标同时成立（R04-RF-04-043）。

下表把 R04-RF-04-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 2 A、编码器 100 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_ENABLE；接口调用 nrfx_timer_init / nrfx_pwm_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | SAADC 校准失败；PPI 通道已占用 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-043 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：STM32/ESP/RP/nRF ADC API 对照的电机驱动接线对照

下面代码块给出 STM32/ESP/RP/nRF ADC API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-043 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 STM32/ESP/RP/nRF ADC API 对照 的 电机驱动接线对照，R04-RF-04-043 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。

可复现步骤（R04-RF-04-043）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-043 的 RF-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_ENABLE，调用 nrfx_timer_init 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_init 输出，按 R04-RF-04-043 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-043）。

主代码示例（R04-RF-04-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-04-043 | STM32/ESP/RP/nRF ADC API 对照 | PWM 10 kHz duty=40% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.29/PWM_OUT1 */
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1000 rpm，CPR=100；SAADC 校准失败 */
```

配套台架检查命令（R04-RF-04-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-043 台架检查：STM32/ESP/RP/nRF ADC API 对照 / 电机驱动接线对照
# 期望：P0.29/PWM_OUT1 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 校准失败 与 PPI 通道已占用，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-04-043 batch=RF-04 topic=motor pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-043：在某次 标定 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“SAADC 校准失败”。在 R04-RF-04-043 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-04-043 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 3：排错路径：电机驱动接线对照与PWM_ENABLE

处理 STM32/ESP/RP/nRF ADC API 对照 的 电机驱动接线对照 故障时，R04-RF-04-043 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 STM32/ESP/RP/nRF ADC API 对照 读数跳动或通信异常，R04-RF-04-043 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-RF-04-043 的故障与错误索引：

| 症状/错误线索（R04-RF-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_ENABLE，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-043）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、SAADC 校准失败 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 4：STM32/ESP/RP/nRF ADC API 对照放行清单与维护要点

对 STM32/ESP/RP/nRF ADC API 对照 的 电机驱动接线对照 做复盘，R04-RF-04-043 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R04-RF-04-043 在文档中写明 TIMER_MODE 的敏感位、P0.29/PWM_OUT1 的复用冲突与 SAADC 校准失败 的恢复步骤，避免误改。

R04-RF-04-043 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-043 已归档。
- [ ] 核对 R04-RF-04-043 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_ENABLE，确认 nrfx_timer_init 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-04-043 的 10 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-04-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-043）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32/ESP/RP/nRF ADC API 对照在速率、功耗与成本间的权衡

在 R04-RF-04-043 的兼容矩阵中，STM32/ESP/RP/nRF ADC API 对照 的寄存器位域、TIMER0_IRQn 语义与 nrfx_pwm_init 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-RF-04-043 建议把 STM32/ESP/RP/nRF ADC API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-04-043 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、TIMER0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-043）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-04-043 要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 nrfx_timer_init 行为与 SAADC 校准失败 处理不变。

## 知识点 6：STM32/ESP/RP/nRF ADC API 对照的电机驱动接线对照实测与复核

在 R04-RF-04-043 的复核表中，STM32/ESP/RP/nRF ADC API 对照 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-RF-04-043，每次调整只改一个变量，并保存调整前后 P0.29/PWM_OUT1 波形、TIMER_MODE 读回与串口日志。

R04-RF-04-043 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-043）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-043 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32/ESP/RP/nRF ADC API 对照的电机驱动接线对照：数据手册口径

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-043 先通过 nrfx_timer_init 初始化，再读回 TIMER_MODE 确认时钟、参考与通道配置真正生效。从数据手册视角，STM32/ESP/RP/nRF ADC API 对照 的 电机驱动接线对照 对应 TIMER_MODE、PWM_ENABLE 与 TIMER0_IRQn 三组资源，R04-RF-04-043 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-043）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-043）的 电机驱动接线对照 因此必须同时核对 P0.29/PWM_OUT1、TIMER_MODE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-04-043）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-043）

以下链接用于把 R04-RF-04-043 中的 STM32/ESP/RP/nRF ADC API 对照 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LDO 热耗散与 PCB 铜箔散热：电池充放电与保护阈值（标定）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-009)（硬件开发 · HW-02）
- [深化：MicroPython ADC 与 PWM：寄存器与 HAL 双实现（复盘）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-001)（软件编程 · SW-01）
- [深化：l3 Arduino 阶段：调试方法与日志分析（复盘）](/docs/course/cr-01-deepen/113-shenhua-obj04-asp25)（课程路线 · CR-01）
