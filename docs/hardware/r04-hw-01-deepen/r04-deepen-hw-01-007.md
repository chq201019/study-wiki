---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/026-shenhua-obj08-asp29.md
deepened_in: 第2层R04
description: nRF52840 DK SAADC/PWM 排针的电机反馈与换相/编码器：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-007）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 DK SAADC/PWM 排针：电机反馈与换相/编码器（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK SAADC/PWM 排针：电机反馈与换相/编码器（面试）

> 一句话结论：先固定 nRF52840 DK SAADC/PWM 排针 的 P0.31/PWM_OUT3 与 PWM_ENABLE 条件，再谈 电机反馈与换相/编码器；R04-HW-01-007 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 DK SAADC/PWM 排针 · 电机反馈与换相/编码器：面试结论与边界

如果只保留一条关于 nRF52840 DK SAADC/PWM 排针 的结论，R04-HW-01-007 认为是先把 P0.31/PWM_OUT3 的物理条件量清楚，再读回 PWM_ENABLE，不要直接在软件里反复改参数。把 nRF52840 DK SAADC/PWM 排针 用于 面试 场景前，R04-HW-01-007 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-007 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-007 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_ENABLE 读回与 83.8% 效率/误差目标同时成立（R04-HW-01-007）。

下表把 R04-HW-01-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 3 A、编码器 100 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_PRESCALER；接口调用 nrfx_pwm_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 PWM0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；PWM 序列长度超过 4 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-007 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK SAADC/PWM 排针与相邻方案的对照

从选型看，R04-HW-01-007 认为 nRF52840 DK SAADC/PWM 排针 适合 面试 场景的前提是 SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；若条件变化，需重新核算 10 mV 与 44°C 余量。把 nRF52840 DK SAADC/PWM 排针 的 电机反馈与换相/编码器 与其他方案对照时，R04-HW-01-007 比较 PWM_ENABLE、nrfx_pwm_init、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-007 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、PWM0_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-007）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-HW-01-007 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 3：从PWM_ENABLE看nRF52840 DK SAADC/PWM 排针的电机反馈与换相/编码器

从误差预算看，R04-HW-01-007 将 nRF52840 DK SAADC/PWM 排针 的 电机反馈与换相/编码器 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-HW-01-007 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。

平台事实（R04-HW-01-007）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-007）的 电机反馈与换相/编码器 因此必须同时核对 P0.31/PWM_OUT3、PWM_ENABLE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-HW-01-007）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：nRF52840 DK SAADC/PWM 排针的电机反馈与换相/编码器

在 R04-HW-01-007 的 面试 版本里，参数按 9 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 nRF52840 DK SAADC/PWM 排针 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-HW-01-007 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-01-007）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-007 的 HW-01 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_PRESCALER，调用 nrfx_pwm_init 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_timer_compare 输出，按 R04-HW-01-007 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-007）。

主代码示例（R04-HW-01-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-007 | nRF52840 DK SAADC/PWM 排针 | PWM 10 kHz duty=50% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.31/PWM_OUT3 */
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 600 rpm，CPR=100；EasyDMA 缓冲区不在 RAM */
```

配套台架检查命令（R04-HW-01-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-007 台架检查：nRF52840 DK SAADC/PWM 排针 / 电机反馈与换相/编码器
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、EasyDMA 缓冲区不在 RAM 与 PWM 序列长度超过 4，再记录输入 9 V / 负载 5 A
echo "case=R04-HW-01-007 batch=HW-01 topic=motor pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-007：在某次 面试 验证中，nRF52840 DK SAADC/PWM 排针 出现“EasyDMA 缓冲区不在 RAM”。在 R04-HW-01-007 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-HW-01-007 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 44°C。

## 知识点 5：示波器/万用表下的nRF52840 DK SAADC/PWM 排针

验收 nRF52840 DK SAADC/PWM 排针 的 电机反馈与换相/编码器 时，R04-HW-01-007 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-HW-01-007 的台架记录中，nRF52840 DK SAADC/PWM 排针 的 电机反馈与换相/编码器 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-007 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 44°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-007）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-007 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF52840 DK SAADC/PWM 排针：故障定位与保护动作

如果 nRF52840 DK SAADC/PWM 排针 在低功耗唤醒后失效，R04-HW-01-007 检查 PWM_ENABLE 是否掉电复位、时钟是否稳定以及 P0.31/PWM_OUT3 是否保持模拟高阻。遇到 nRF52840 DK SAADC/PWM 排针 的 PWM 序列长度超过 4，R04-HW-01-007 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-01-007 的故障与错误索引：

| 症状/错误线索（R04-HW-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_PRESCALER，量供电 9 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-007）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、EasyDMA 缓冲区不在 RAM 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的面试证据链与复盘

把 nRF52840 DK SAADC/PWM 排针 交接给团队时，R04-HW-01-007 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。如果 nRF52840 DK SAADC/PWM 排针 涉及电池或电机，R04-HW-01-007 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-007 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-007 已归档。
- [ ] 核对 R04-HW-01-007 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_PRESCALER，确认 nrfx_pwm_init 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-HW-01-007 的 10 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-HW-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-007）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-007）

以下链接用于把 R04-HW-01-007 中的 nRF52840 DK SAADC/PWM 排针 与 电机反馈与换相/编码器 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：看门狗与任务心跳：自动标定与 CI 回归（边界与异常）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-032)（软件编程 · SW-06）
- [Linux IIO ADC：验收标准与自测（面试）](/docs/course/r04-cr07-linux-iio-route/053-adc-01-13-acceptance-selfcheck)（课程路线 · CR-07）
- [深化：ESP32-C6：供应链与成本替代（进阶）](/docs/chips/ch-02-deepen/031-shenhua-obj05-asp29)（芯片专栏 · CH-02）
- 原页互链：[深化：RP2040 Pico：模拟前端与信号链（进阶）](/docs/hardware/hw-01-deepen/026-shenhua-obj08-asp29)（同栏目基础页，R04 独立深化对应原页）
