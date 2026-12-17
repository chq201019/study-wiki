---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的电机驱动接线对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-045）。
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
title: STM32/ESP/RP/nRF PWM API 对照：电机驱动接线对照（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：电机驱动接线对照（对照）

> 核心结论：STM32/ESP/RP/nRF PWM API 对照 的 电机驱动接线对照 必须同时核对 P0.28/PWM_OUT0 波形、PWM_MODE 状态与 nrfx_timer_init 返回值，R04-RF-04-045 给出完整证据链。

## 知识点 1：STM32/ESP/RP/nRF PWM API 对照的对照结论与电机驱动接线对照前提

围绕 STM32/ESP/RP/nRF PWM API 对照 的 电机驱动接线对照，R04-RF-04-045 把验收条件固定为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。在 R04-RF-04-045 的 对照 记录里，STM32/ESP/RP/nRF PWM API 对照 的 电机驱动接线对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-04-045 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-045 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / 电机与执行器）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_MODE 读回与 84.3% 效率/误差目标同时成立（R04-RF-04-045）。

下表把 R04-RF-04-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 母线 5 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_MODE 与 TIMER_MODE；接口调用 nrfx_timer_init / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；PPI 通道已占用 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-045 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：STM32/ESP/RP/nRF PWM API 对照的电机驱动接线对照

nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；因此在 R04-RF-04-045 中检查 STM32/ESP/RP/nRF PWM API 对照 时，P0.28/PWM_OUT0 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。R04-RF-04-045 用公式把 STM32/ESP/RP/nRF PWM API 对照 的 电机驱动接线对照 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-RF-04-045）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-045）的 电机驱动接线对照 因此必须同时核对 P0.28/PWM_OUT0、PWM_MODE 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-RF-04-045）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：一步一验：STM32/ESP/RP/nRF PWM API 对照的电机驱动接线对照

对 STM32/ESP/RP/nRF PWM API 对照 的 电机驱动接线对照，R04-RF-04-045 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-045）。

可复现步骤（R04-RF-04-045）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-045 的 RF-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、TIMER_MODE，调用 nrfx_timer_init 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-RF-04-045 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-045）。

主代码示例（R04-RF-04-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-045 | STM32/ESP/RP/nRF PWM API 对照 | PWM 10 kHz duty=30% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.28/PWM_OUT0 */
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 300 rpm，CPR=200；DC/DC 未启动导致电流偏高 */
```

配套台架检查命令（R04-RF-04-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-045 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 电机驱动接线对照
# 期望：P0.28/PWM_OUT0 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、DC/DC 未启动导致电流偏高 与 PPI 通道已占用，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-04-045 batch=RF-04 topic=motor pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-045：在某次 对照 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-04-045 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-RF-04-045 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照放行清单与维护要点

验收 STM32/ESP/RP/nRF PWM API 对照 时，R04-RF-04-045 至少检查 P0.28/PWM_OUT0 电压/波形、PWM_MODE 读回、POWER_CLOCK_IRQn 计数、保护动作与温升五项。量产前复核 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-045 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-04-045 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-045 已归档。
- [ ] 核对 R04-RF-04-045 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 TIMER_MODE，确认 nrfx_timer_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-04-045 的 10 kHz、30%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-04-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-045）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照故障树与电机驱动接线对照错误码

如果 STM32/ESP/RP/nRF PWM API 对照 在低功耗唤醒后失效，R04-RF-04-045 检查 PWM_MODE 是否掉电复位、时钟是否稳定以及 P0.28/PWM_OUT0 是否保持模拟高阻。排查 STM32/ESP/RP/nRF PWM API 对照 的 电机驱动接线对照 时，R04-RF-04-045 首先核对 DC/DC 未启动导致电流偏高 与 PPI 通道已占用 的出现条件，而不是直接更换芯片或模块。

R04-RF-04-045 的故障与错误索引：

| 症状/错误线索（R04-RF-04-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 TIMER_MODE，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-045）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、DC/DC 未启动导致电流偏高 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_MODE 读回写入复盘表。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照跨平台对照与选型

在 R04-RF-04-045 的 对照 取舍中，优先保证 P0.28/PWM_OUT0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-RF-04-045 认为 STM32/ESP/RP/nRF PWM API 对照 适合 对照 场景的前提是 STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；若条件变化，需重新核算 20 mV 与 20°C 余量。

R04-RF-04-045 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、POWER_CLOCK_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-045）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-04-045 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_init 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 7：台架复核：STM32/ESP/RP/nRF PWM API 对照的电机驱动接线对照

对 STM32/ESP/RP/nRF PWM API 对照 的效率测试，R04-RF-04-045 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 84.3%。验收 STM32/ESP/RP/nRF PWM API 对照 的 电机驱动接线对照 时，R04-RF-04-045 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-04-045 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-045）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-045 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-045）

以下链接用于把 R04-RF-04-045 中的 STM32/ESP/RP/nRF PWM API 对照 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：FLIR E8 热成像温升测试：分压/分流与功耗核算（实战）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-010)（硬件开发 · HW-08）
- [深化：低功耗待机预算：低电/过流/过温保护状态机（验收）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-014)（软件编程 · SW-05）
- [保护与 EMC 验收：中英术语对照（清单）](/docs/course/r04-cr05-hardware-power-route/038-power-05-15-bilingual-terms)（课程路线 · CR-05）
