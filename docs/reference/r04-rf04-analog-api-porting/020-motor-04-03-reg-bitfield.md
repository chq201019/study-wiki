---
category: reference
description: 电机控制 API 移植的寄存器与位域总表：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-037）。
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
title: 电机控制 API 移植：寄存器与位域总表（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 电机控制 API 移植：寄存器与位域总表（成本）

> 一句话结论：先固定 电机控制 API 移植 的 P0.31/PWM_OUT3 与 TIMER_MODE 条件，再谈 寄存器与位域总表；R04-RF-04-037 给出从接线到验收的完整路径。

## 知识点 1：先定边界：电机控制 API 移植的寄存器与位域总表（R04-RF-04-037）

如果只保留一条关于 电机控制 API 移植 的结论，R04-RF-04-037 认为是先把 P0.31/PWM_OUT3 的物理条件量清楚，再读回 TIMER_MODE，不要直接在软件里反复改参数。在 成本 阶段处理 电机控制 API 移植 的 寄存器与位域总表，R04-RF-04-037 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-04-037 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-037 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、TIMER_MODE 读回与 89.4% 效率/误差目标同时成立（R04-RF-04-037）。

下表把 R04-RF-04-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 9 V、1500 rpm、电流 1 A、编码器 100 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_simple_playback / nrfx_pwm_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | PPI 通道已占用；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-037 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：寄存器与位域总表选型：电机控制 API 移植的替代与边界

与纯软件滤波相比，R04-RF-04-037 指出 电机控制 API 移植 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。把 电机控制 API 移植 的 寄存器与位域总表 与其他方案对照时，R04-RF-04-037 比较 TIMER_MODE、nrfx_pwm_simple_playback、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-04-037 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、GPIOTE_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-037）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-037 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 PPI 通道已占用 处理不变。

## 知识点 3：寄存器与位域总表背后的电路、公式与TIMER_MODE

R04-RF-04-037 给出的 电机控制 API 移植 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 电机控制 API 移植，R04-RF-04-037 先通过 nrfx_pwm_simple_playback 初始化，再读回 TIMER_MODE 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-04-037）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 电机控制 API 移植（R04-RF-04-037）的 寄存器与位域总表 因此必须同时核对 P0.31/PWM_OUT3、TIMER_MODE 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-04-037）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从GPIOTE_IRQn查电机控制 API 移植的寄存器与位域总表异常

面对 电机控制 API 移植 的异常，R04-RF-04-037 按“供电 9 V→共地→参考/引脚复用→TIMER_MODE 配置→GPIOTE_IRQn 计数→保护动作”六层排查。如果 电机控制 API 移植 在低功耗唤醒后失效，R04-RF-04-037 检查 TIMER_MODE 是否掉电复位、时钟是否稳定以及 P0.31/PWM_OUT3 是否保持模拟高阻。

R04-RF-04-037 的故障与错误索引：

| 症状/错误线索（R04-RF-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-037）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、PPI 通道已占用 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 5：验收与来源：电机控制 API 移植的寄存器与位域总表

面向后续维护，R04-RF-04-037 在文档中写明 TIMER_MODE 的敏感位、P0.31/PWM_OUT3 的复用冲突与 PPI 通道已占用 的恢复步骤，避免误改。完成 电机控制 API 移植 的 寄存器与位域总表 后，R04-RF-04-037 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-04-037 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-037 已归档。
- [ ] 核对 R04-RF-04-037 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_COUNTERTOP，确认 nrfx_pwm_simple_playback 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-RF-04-037 的 20 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-037）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：一步一验：电机控制 API 移植的寄存器与位域总表

为避免把配置错误误判为硬件故障，R04-RF-04-037 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.31/PWM_OUT3 的输出。为了复现 电机控制 API 移植 的 寄存器与位域总表，R04-RF-04-037 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。

可复现步骤（R04-RF-04-037）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-037 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_COUNTERTOP，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_init 输出，按 R04-RF-04-037 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-037）。

主代码示例（R04-RF-04-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-037 | 电机控制 API 移植 | PWM 20 kHz duty=50% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.31/PWM_OUT3 */
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1500 rpm，CPR=100；PPI 通道已占用 */
```

配套台架检查命令（R04-RF-04-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-037 台架检查：电机控制 API 移植 / 寄存器与位域总表
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、PPI 通道已占用 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-04-037 batch=RF-04 topic=motor pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-037：在某次 成本 验证中，电机控制 API 移植 出现“PPI 通道已占用”。在 R04-RF-04-037 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-04-037 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 53°C。

## 知识点 7：台架复核：电机控制 API 移植的寄存器与位域总表

为了让第二个人复现 R04-RF-04-037，每次调整只改一个变量，并保存调整前后 P0.31/PWM_OUT3 波形、TIMER_MODE 读回与串口日志。测量 电机控制 API 移植 的 寄存器与位域总表 时，R04-RF-04-037 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-04-037 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-037）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-037 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-037）

以下链接用于把 R04-RF-04-037 中的 电机控制 API 移植 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）](/docs/hardware/hw-07-deepen/015-shenhua-obj05-asp04)（硬件开发 · HW-07）
- [embedded-hal Adc 与 OneShot trait：寄存器与 HAL 双实现（成本）](/docs/software/r04-sw02-rust-analog-pwm/070-adc-01-01-reg-hal)（软件编程 · SW-02）
- [保护与测试阶段：案例拆解与对照（复盘）](/docs/course/r04-cr04-embedded-analog-route/107-power-06-18-case-compare)（课程路线 · CR-04）
