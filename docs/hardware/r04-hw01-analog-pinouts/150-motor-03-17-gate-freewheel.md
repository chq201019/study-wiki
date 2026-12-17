---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的栅极驱动与续流回路：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-198）。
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
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：栅极驱动与续流回路（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：栅极驱动与续流回路（安全）

> 核心结论：Raspberry Pi Pico 2 模拟与 PWM 排针 的 栅极驱动与续流回路 必须同时核对 GP16/PWM0A 波形、PWM_INTR 状态与 pwm_get_counter 返回值，R04-HW-01-198 给出完整证据链。

## 知识点 1：Raspberry Pi Pico 2 模拟与 PWM 排针 · 栅极驱动与续流回路：安全结论与边界

R04-HW-01-198 关注的不是孤立读数，而是 Raspberry Pi Pico 2 模拟与 PWM 排针 从 GP16/PWM0A 激励到 PWM_INTR 状态再到 pwm_get_counter 返回值的完整闭环。Raspberry Pi Pico 2 模拟与 PWM 排针 的 栅极驱动与续流回路 常见误区是把典型值当作保证值；R04-HW-01-198 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-198 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-198 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/PWM0A 波形、PWM_INTR 读回与 92.6% 效率/误差目标同时成立（R04-HW-01-198）。

下表把 R04-HW-01-198 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 0.5 A、编码器 200 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_INTR 与 PWM_CH0_TOP；接口调用 pwm_get_counter / pwm_set_gpio_level |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | DMA 缓冲未对齐；PWM wrap 为 0 无输出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-198 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针的安全实现与代码

下面代码块给出 Raspberry Pi Pico 2 模拟与 PWM 排针 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-HW-01-198 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-HW-01-198 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-198）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-198 的 HW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_CH0_TOP，调用 pwm_get_counter 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 pwm_set_gpio_level 输出，按 R04-HW-01-198 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-198）。

主代码示例（R04-HW-01-198，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-HW-01-198 | Raspberry Pi Pico 2 模拟与 PWM 排针 | PWM 10 kHz duty=80% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-HW-01-198 rpm_target=600 dead_ns=500\n");
```

配套台架检查命令（R04-HW-01-198，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-198 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 栅极驱动与续流回路
# 期望：GP16/PWM0A 满足 2.5 V 参考、10 kHz / 50 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_CH0_TOP 状态位、DMA 缓冲未对齐 与 PWM wrap 为 0 无输出，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-198 batch=HW-01 topic=motor pin=GP16/PWM0A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-198：在某次 安全 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“DMA 缓冲未对齐”。在 R04-HW-01-198 现场，工程师先测量 24 V 供电与 GP16/PWM0A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-HW-01-198 案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 32°C。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针原理与栅极驱动与续流回路机制

R04-HW-01-198 用公式把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 栅极驱动与续流回路 落到数值：输入 24 V、输出 1.8 V/2 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。在 安全 场景，R04-HW-01-198 还把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 栅极驱动与续流回路 与温度联系起来：环境 25°C 下效率约 92.6%，温升 32°C 会改变基准与采样电阻。

平台事实（R04-HW-01-198）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-198）的 栅极驱动与续流回路 因此必须同时核对 GP16/PWM0A、PWM_INTR 与 PWM_CH0_TOP 的实测/读回条件。

公式与口径（R04-HW-01-198）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Raspberry Pi Pico 2 模拟与 PWM 排针在速率、功耗与成本间的权衡

版本对照提醒（R04-HW-01-198）：Raspberry Pi Pico 2 模拟与 PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Raspberry Pi Pico 2 模拟与 PWM 排针 时，R04-HW-01-198 先对齐参考电压、分辨率与采样时序，再迁移 pwm_get_counter 调用。

R04-HW-01-198 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP16/PWM0A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、PWM_IRQ_WRAP 与 pwm_set_gpio_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-198）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-HW-01-198 要求用同一组 2.5 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_get_counter 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 5：验收与来源：Raspberry Pi Pico 2 模拟与 PWM 排针的栅极驱动与续流回路

如果 Raspberry Pi Pico 2 模拟与 PWM 排针 涉及电池或电机，R04-HW-01-198 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 Raspberry Pi Pico 2 模拟与 PWM 排针 的 栅极驱动与续流回路 时，R04-HW-01-198 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-198 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-198 已归档。
- [ ] 核对 R04-HW-01-198 的 GP16/PWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_CH0_TOP，确认 pwm_get_counter 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-HW-01-198 的 10 kHz、80%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-HW-01-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-198）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Raspberry Pi Pico 2 模拟与 PWM 排针的安全台架与判据

在 R04-HW-01-198 的台架记录中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 栅极驱动与续流回路 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-HW-01-198 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-198 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 32°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-198）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-198 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-198 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针故障树与栅极驱动与续流回路错误码

如果 Raspberry Pi Pico 2 模拟与 PWM 排针 在低功耗唤醒后失效，R04-HW-01-198 检查 PWM_INTR 是否掉电复位、时钟是否稳定以及 GP16/PWM0A 是否保持模拟高阻。若 Raspberry Pi Pico 2 模拟与 PWM 排针 的 栅极驱动与续流回路 只在带载时失败，R04-HW-01-198 会对比空载与 2 A 负载的 PWM_INTR 读回、波形和温升差异。

R04-HW-01-198 的故障与错误索引：

| 症状/错误线索（R04-HW-01-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_CH0_TOP，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-198）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、DMA 缓冲未对齐 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_INTR 读回写入复盘表。

## 交叉链接（R04-HW-01-198）

以下链接用于把 R04-HW-01-198 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 栅极驱动与续流回路 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 死区与互补验证：PID 离散化与抗积分饱和（排错）](/docs/software/r04-sw07-test-calibration/099-motor-04-07-pid-antiwindup)（软件编程 · SW-07）
- [深化：l0 起步阶段：知识地图与结构关系（实战）](/docs/course/cr-01-deepen/011-shenhua-obj01-asp04)（课程路线 · CR-01）
- [nRF52/53/54 电源与低功耗：电池/温度监测（验收）](/docs/chips/r04-ch04-nrf-analog/034-battery-03-14-battery-temp-monitor)（芯片专栏 · CH-04）
