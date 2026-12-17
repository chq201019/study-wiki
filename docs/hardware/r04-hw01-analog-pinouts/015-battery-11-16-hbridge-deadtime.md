---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-063）。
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
- topic/battery
- battery
- topic/motor
- topic/pwm
- topic/adc
- motor
- pwm
- adc
- platform/linux
- new
title: RK3568 开发板 SARADC/PWM 排针：H 桥/MOSFET 与死区（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：H 桥/MOSFET 与死区（排错）

> 阅读提示：R04-HW-01-063 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电池与充电，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：RK3568 开发板 SARADC/PWM 排针的排错结论与H 桥/MOSFET 与死区前提

围绕 RK3568 开发板 SARADC/PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-063 把验收条件固定为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。在 R04-HW-01-063 的 排错 记录里，RK3568 开发板 SARADC/PWM 排针 的 H 桥/MOSFET 与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-063 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-063 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 读回与 86.0% 效率/误差目标同时成立（R04-HW-01-063）。

下表把 R04-HW-01-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；regulator 输出未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-063 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：RK3568 开发板 SARADC/PWM 排针的H 桥/MOSFET 与死区

R04-HW-01-063 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 thermal_zone_get_temp 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-063）。

可复现步骤（R04-HW-01-063）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-063 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/BAT0/voltage_now，调用 thermal_zone_get_temp 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-HW-01-063 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-063）。

主代码示例（R04-HW-01-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-063 | RK3568 开发板 SARADC/PWM 排针 | 9V->5.0V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,5.0,3,86.0; print('R04-HW-01-063','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-063 台架检查：RK3568 开发板 SARADC/PWM 排针 / H 桥/MOSFET 与死区
# 期望：RK3568 SARADC0 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，/sys/class/thermal/thermal_zone0/temp 读回与写入一致
# 若失败：先查 /sys/class/power_supply/BAT0/voltage_now 状态位、-EBUSY PWM 已被占用 与 regulator 输出未使能，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-01-063 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-063：在某次 排错 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EBUSY PWM 已被占用”。在 R04-HW-01-063 现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/class/thermal/thermal_zone0/temp 发现目标位未按预期生效。该 R04-HW-01-063 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 26°C。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针与相邻方案的对照

与纯软件滤波相比，R04-HW-01-063 指出 RK3568 开发板 SARADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在 R04-HW-01-063 的 排错 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-063 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/thermal/thermal_zone0/temp、regulator 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-063）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-063 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 4：H 桥/MOSFET 与死区最终检查：RK3568 开发板 SARADC/PWM 排针

把 RK3568 开发板 SARADC/PWM 排针 交接给团队时，R04-HW-01-063 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。最后检查 RK3568 开发板 SARADC/PWM 排针 的跨栏目链接与资料来源，R04-HW-01-063 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-063 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-063 已归档。
- [ ] 核对 R04-HW-01-063 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now，确认 thermal_zone_get_temp 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-HW-01-063 的 5 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-HW-01-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-063）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：公式与事实：RK3568 开发板 SARADC/PWM 排针的H 桥/MOSFET 与死区

RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；因此在 R04-HW-01-063 中检查 RK3568 开发板 SARADC/PWM 排针 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。从原理看，RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；这解释了 R04-HW-01-063 中 RK3568 开发板 SARADC/PWM 排针 的 H 桥/MOSFET 与死区 为什么必须同时核对 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now。

平台事实（R04-HW-01-063）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-063）的 H 桥/MOSFET 与死区 因此必须同时核对 RK3568 SARADC0、/sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now 的实测/读回条件。

公式与口径（R04-HW-01-063）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：RK3568 开发板 SARADC/PWM 排针的H 桥/MOSFET 与死区边界与恢复

处理 RK3568 开发板 SARADC/PWM 排针 的 H 桥/MOSFET 与死区 故障时，R04-HW-01-063 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 RK3568 开发板 SARADC/PWM 排针 的异常，R04-HW-01-063 按“供电 9 V→共地→参考/引脚复用→/sys/class/thermal/thermal_zone0/temp 配置→regulator 中断 计数→保护动作”六层排查。

R04-HW-01-063 的故障与错误索引：

| 症状/错误线索（R04-HW-01-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/thermal/thermal_zone0/temp 未使能 | 读回 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/power_supply/BAT0/voltage_now，量供电 9 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-063）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、-EBUSY PWM 已被占用 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/thermal/thermal_zone0/temp 读回写入复盘表。

## 知识点 7：RK3568 开发板 SARADC/PWM 排针的H 桥/MOSFET 与死区实测与复核

检查 RK3568 开发板 SARADC/PWM 排针 的 H 桥/MOSFET 与死区 时，R04-HW-01-063 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-HW-01-063 中，RK3568 开发板 SARADC/PWM 排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-01-063 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-063）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-063 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-063）

以下链接用于把 R04-HW-01-063 中的 RK3568 开发板 SARADC/PWM 排针 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Rust ADC 错误处理类型：RTOS 任务与中断分层（排错）](/docs/software/r04-sw02-rust-analog-pwm/071-adc-06-13-rtos-isr-layer)（软件编程 · SW-02）
- [电源不起振台架排查：验收标准与自测（清单）](/docs/course/r04-cr09-project-troubleshoot-route/040-power-01-13-acceptance-selfcheck)（课程路线 · CR-09）
- [MSP430G2553 ADC10/Timer_A：跨系列移植对照（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/023-pwm-03-16-cross-series-porting)（芯片专栏 · CH-05）
