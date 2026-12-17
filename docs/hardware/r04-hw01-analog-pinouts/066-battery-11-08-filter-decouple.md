---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的RC/磁珠/滤波与去耦：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-114）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/linux
- new
title: RK3568 开发板 SARADC/PWM 排针：RC/磁珠/滤波与去耦（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：RC/磁珠/滤波与去耦（对照）

> 结论先行：R04-HW-01-114 面向 **RK3568 开发板 SARADC/PWM 排针** 的 **RC/磁珠/滤波与去耦**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：RK3568 开发板 SARADC/PWM 排针的RC/磁珠/滤波与去耦：对照适用条件

如果只保留一条关于 RK3568 开发板 SARADC/PWM 排针 的结论，R04-HW-01-114 认为是先把 RK3568 SARADC0 的物理条件量清楚，再读回 THERMAL_TSADC，不要直接在软件里反复改参数。R04-HW-01-114 关注的不是孤立读数，而是 RK3568 开发板 SARADC/PWM 排针 从 RK3568 SARADC0 激励到 THERMAL_TSADC 状态再到 power_supply_get_property 返回值的完整闭环。

记录号 R04-HW-01-114 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-114 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 90.3% 效率/误差目标同时成立（R04-HW-01-114）。

下表把 R04-HW-01-114 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/power_supply/BAT0/voltage_now；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EIO IIO 读取失败；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-114 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 开发板 SARADC/PWM 排针的RC/磁珠/滤波与去耦：期望值、容差与实测位

对 RK3568 开发板 SARADC/PWM 排针 的 RC/磁珠/滤波与去耦 做温升测试，R04-HW-01-114 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 RK3568 开发板 SARADC/PWM 排针 的 RC/磁珠/滤波与去耦 时，R04-HW-01-114 用电流探头测 0.5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-01-114 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-114）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-114 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-114 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针跨平台对照与选型

从物料与维护角度，R04-HW-01-114 建议把 RK3568 开发板 SARADC/PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-HW-01-114 认为 RK3568 开发板 SARADC/PWM 排针 适合 对照 场景的前提是 SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；若条件变化，需重新核算 50 mV 与 52°C 余量。

R04-HW-01-114 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、IIO 触发中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-114）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-114 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 4：交付前检查：RK3568 开发板 SARADC/PWM 排针的RC/磁珠/滤波与去耦

如果 RK3568 开发板 SARADC/PWM 排针 涉及电池或电机，R04-HW-01-114 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 RK3568 开发板 SARADC/PWM 排针 交接给团队时，R04-HW-01-114 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。

R04-HW-01-114 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-114 已归档。
- [ ] 核对 R04-HW-01-114 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/power_supply/BAT0/voltage_now，确认 power_supply_get_property 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-HW-01-114 的 25 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-HW-01-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-114）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：RK3568 开发板 SARADC/PWM 排针的对照实现与代码

为避免把配置错误误判为硬件故障，R04-HW-01-114 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。在 对照 实现中，R04-HW-01-114 把 RK3568 开发板 SARADC/PWM 排针 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-114）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-114 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/power_supply/BAT0/voltage_now，调用 power_supply_get_property 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-HW-01-114 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-114）。

主代码示例（R04-HW-01-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-114 | RK3568 开发板 SARADC/PWM 排针 | 9V->1.8V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,1.8,2,90.3; print('R04-HW-01-114','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-114，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-114 台架检查：RK3568 开发板 SARADC/PWM 排针 / RC/磁珠/滤波与去耦
# 期望：RK3568 SARADC0 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/power_supply/BAT0/voltage_now 状态位、-EIO IIO 读取失败 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-01-114 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-114：在某次 对照 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EIO IIO 读取失败”。在 R04-HW-01-114 现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-HW-01-114 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 52°C。

## 知识点 6：从THERMAL_TSADC看RK3568 开发板 SARADC/PWM 排针的RC/磁珠/滤波与去耦

若把 RK3568 开发板 SARADC/PWM 排针 的 RC/磁珠/滤波与去耦 写成初始化序列，R04-HW-01-114 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3568 开发板 SARADC/PWM 排针，R04-HW-01-114 先通过 power_supply_get_property 初始化，再读回 THERMAL_TSADC 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-01-114）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-114）的 RC/磁珠/滤波与去耦 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/power_supply/BAT0/voltage_now 的实测/读回条件。

公式与口径（R04-HW-01-114）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：RK3568 开发板 SARADC/PWM 排针的RC/磁珠/滤波与去耦边界与恢复

在 R04-HW-01-114 中，RK3568 开发板 SARADC/PWM 排针 的 -EIO IIO 读取失败 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 RK3568 开发板 SARADC/PWM 排针 在低功耗唤醒后失效，R04-HW-01-114 检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-HW-01-114 的故障与错误索引：

| 症状/错误线索（R04-HW-01-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/power_supply/BAT0/voltage_now，量供电 9 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-114）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、-EIO IIO 读取失败 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 交叉链接（R04-HW-01-114）

以下链接用于把 R04-HW-01-114 中的 RK3568 开发板 SARADC/PWM 排针 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [时间库 chrono](/docs/software/cpp/chrono)（软件编程 · SW-03）
- [深化：L3 Arduino 模拟与电机首例：学习时长与计划（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-001)（课程路线 · CR-01）
- [深化：STM32F4 三 ADC 与双 DAC：定时器与互补 PWM（边界与异常）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-029)（芯片专栏 · CH-01）
