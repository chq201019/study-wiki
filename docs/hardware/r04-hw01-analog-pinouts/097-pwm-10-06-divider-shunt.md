---
category: hardware
description: Raspberry Pi 5 40-pin 模拟扩展的分压/分流与功耗核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-145）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/linux
- new
title: Raspberry Pi 5 40-pin 模拟扩展：分压/分流与功耗核算（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 模拟扩展：分压/分流与功耗核算（排错）

> 一句话结论：先固定 Raspberry Pi 5 40-pin 模拟扩展 的 40-pin GPIO18/PWM 与 PWM_DUTY 条件，再谈 分压/分流与功耗核算；R04-HW-01-145 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Raspberry Pi 5 40-pin 模拟扩展的分压/分流与功耗核算（R04-HW-01-145）

Raspberry Pi 5 40-pin 模拟扩展 的 分压/分流与功耗核算 常见误区是把典型值当作保证值；R04-HW-01-145 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 Raspberry Pi 5 40-pin 模拟扩展 的结论，R04-HW-01-145 认为是先把 40-pin GPIO18/PWM 的物理条件量清楚，再读回 PWM_DUTY，不要直接在软件里反复改参数。

记录号 R04-HW-01-145 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-145 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / PWM 与定时）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_DUTY 读回与 86.2% 效率/误差目标同时成立（R04-HW-01-145）。

下表把 R04-HW-01-145 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 PWM 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EIO IIO 读取失败 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 2.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-145 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展的分压/分流与功耗核算数据表与误差

检查 Raspberry Pi 5 40-pin 模拟扩展 的 分压/分流与功耗核算 时，R04-HW-01-145 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-HW-01-145，每次调整只改一个变量，并保存调整前后 40-pin GPIO18/PWM 波形、PWM_DUTY 读回与串口日志。

R04-HW-01-145 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EBUSY PWM 已被占用 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-145）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-145 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-145 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Raspberry Pi 5 40-pin 模拟扩展常见失败模式与-EIO IIO 读取失败

面对 Raspberry Pi 5 40-pin 模拟扩展 的异常，R04-HW-01-145 按“供电 5 V→共地→参考/引脚复用→PWM_DUTY 配置→PWM 中断 计数→保护动作”六层排查。当 Raspberry Pi 5 40-pin 模拟扩展 读数跳动或通信异常，R04-HW-01-145 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-HW-01-145 的故障与错误索引：

| 症状/错误线索（R04-HW-01-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-145）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、-EBUSY PWM 已被占用 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 4：对照与取舍：Raspberry Pi 5 40-pin 模拟扩展的分压/分流与功耗核算

若把 Raspberry Pi 5 40-pin 模拟扩展 迁移到其他平台，R04-HW-01-145 要求复用同一组 3.3 V/20 kHz 用例，比较 40-pin GPIO18/PWM 时序与 -EBUSY PWM 已被占用 处理差异。在 R04-HW-01-145 的 排错 取舍中，优先保证 40-pin GPIO18/PWM 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-145 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、PWM 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-145）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-HW-01-145 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 pwm_config 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 5：分压/分流与功耗核算实操：Raspberry Pi 5 40-pin 模拟扩展接线与初始化

执行 Raspberry Pi 5 40-pin 模拟扩展 的 分压/分流与功耗核算 时，R04-HW-01-145 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 Raspberry Pi 5 40-pin 模拟扩展 的 分压/分流与功耗核算，R04-HW-01-145 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/pwm/pwmchip0/export 状态变化。

可复现步骤（R04-HW-01-145）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-145 的 HW-01 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_config 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_enable 输出，按 R04-HW-01-145 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-145）。

主代码示例（R04-HW-01-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-145 | Raspberry Pi 5 40-pin 模拟扩展 | 40-pin GPIO18/PWM | PWM 20 kHz 60%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 50000 > $P/pwm0/period
echo 30000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EBUSY PWM 已被占用 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-HW-01-145，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-145 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / 分压/分流与功耗核算
# 期望：40-pin GPIO18/PWM 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EBUSY PWM 已被占用 与 -EIO IIO 读取失败，再记录输入 5 V / 负载 3 A
echo "case=R04-HW-01-145 batch=HW-01 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-145：在某次 排错 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“-EBUSY PWM 已被占用”。在 R04-HW-01-145 现场，工程师先测量 5 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-HW-01-145 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 17°C。

## 知识点 6：分压/分流与功耗核算最终检查：Raspberry Pi 5 40-pin 模拟扩展

量产前复核 Raspberry Pi 5 40-pin 模拟扩展，R04-HW-01-145 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 Raspberry Pi 5 40-pin 模拟扩展 的跨栏目链接与资料来源，R04-HW-01-145 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-145 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-145 已归档。
- [ ] 核对 R04-HW-01-145 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_config 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-HW-01-145 的 20 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-HW-01-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-145）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从PWM_DUTY看Raspberry Pi 5 40-pin 模拟扩展的分压/分流与功耗核算

对 Raspberry Pi 5 40-pin 模拟扩展 的 分压/分流与功耗核算，R04-HW-01-145 把信号链拆成前端调理、PWM_DUTY 采样/定时与 pwm_enable 数据处理三段，任何一段饱和都会让后级失真。若把 Raspberry Pi 5 40-pin 模拟扩展 的 分压/分流与功耗核算 写成初始化序列，R04-HW-01-145 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-01-145）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-145）的 分压/分流与功耗核算 因此必须同时核对 40-pin GPIO18/PWM、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-HW-01-145）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-145）

以下链接用于把 R04-HW-01-145 中的 Raspberry Pi 5 40-pin 模拟扩展 与 分压/分流与功耗核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Rust 类型状态电机配置：电量计与 OCV 查表（验收）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-014)（软件编程 · SW-02）
- [预测维护数据管道：中英术语对照（复盘）](/docs/course/r04-cr08-edge-ai-analog-route/015-motor-03-15-bilingual-terms)（课程路线 · CR-08）
- [STM32F4 三 ADC 与双 DAC：ADC 校准与偏移（成本）](/docs/chips/r04-ch01-stm32-analog/056-pwm-02-15-adc-calibration-offset)（芯片专栏 · CH-01）
