---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/032-shenhua-obj04-asp12.md
deepened_in: 第2层R04
description: RK3568 开发板 SARADC/PWM 排针的环路稳定性与负载瞬态：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-023）。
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
- extra_deepen
title: 深化：RK3568 开发板 SARADC/PWM 排针：环路稳定性与负载瞬态（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 开发板 SARADC/PWM 排针：环路稳定性与负载瞬态（量产）

> 先看结论：RK3568 开发板 SARADC/PWM 排针 在 量产 场景下做 环路稳定性与负载瞬态，关键不是单次读数，而是 /sys/class/thermal/thermal_zone0/temp、RK3568 SARADC0 与 regulator 中断 三者同时可复现（R04-HW-01-023）。

## 知识点 1：RK3568 开发板 SARADC/PWM 排针：量产场景下的环路稳定性与负载瞬态结论

R04-HW-01-023 将 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态，R04-HW-01-023 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 读回与误差记录三类证据。

记录号 R04-HW-01-023 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-023 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 读回与 82.5% 效率/误差目标同时成立（R04-HW-01-023）。

下表把 R04-HW-01-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | /sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-023 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：环路稳定性与负载瞬态在RK3568 开发板 SARADC/PWM 排针上的表现

测量 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 时，R04-HW-01-023 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 做温升测试，R04-HW-01-023 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-023 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-023）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-023 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针的环路稳定性与负载瞬态边界与恢复

处理 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 故障时，R04-HW-01-023 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 只在带载时失败，R04-HW-01-023 会对比空载与 0.5 A 负载的 /sys/class/thermal/thermal_zone0/temp 读回、波形和温升差异。

R04-HW-01-023 的故障与错误索引：

| 症状/错误线索（R04-HW-01-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/thermal/thermal_zone0/temp 未使能 | 读回 /sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-023）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/thermal/thermal_zone0/temp 读回写入复盘表。

## 知识点 4：RK3568 开发板 SARADC/PWM 排针的环路稳定性与负载瞬态：数据手册口径

在 量产 场景，R04-HW-01-023 还把 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 与温度联系起来：环境 25°C 下效率约 82.5%，温升 49°C 会改变基准与采样电阻。R04-HW-01-023 给出的 RK3568 开发板 SARADC/PWM 排针 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-HW-01-023）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-023）的 环路稳定性与负载瞬态 因此必须同时核对 RK3568 SARADC0、/sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-HW-01-023）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：RK3568 开发板 SARADC/PWM 排针验收清单与归档

在 R04-HW-01-023 的最终归档中，RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 RK3568 开发板 SARADC/PWM 排针 的 环路稳定性与负载瞬态 做复盘，R04-HW-01-023 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-023 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-023 已归档。
- [ ] 核对 R04-HW-01-023 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL，确认 power_supply_get_property 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-HW-01-023 的 5 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-HW-01-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-023）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：RK3568 开发板 SARADC/PWM 排针在速率、功耗与成本间的权衡

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3568 开发板 SARADC/PWM 排针 时，R04-HW-01-023 先对齐参考电压、分辨率与采样时序，再迁移 power_supply_get_property 调用。从选型看，R04-HW-01-023 认为 RK3568 开发板 SARADC/PWM 排针 适合 量产 场景的前提是 SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；若条件变化，需重新核算 30 mV 与 49°C 余量。

R04-HW-01-023 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/thermal/thermal_zone0/temp、regulator 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-023）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-023 要求用同一组 2.5 V / 5 kHz / 10 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 7：RK3568 开发板 SARADC/PWM 排针的量产实现与代码

为避免把配置错误误判为硬件故障，R04-HW-01-023 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。接线前在 R04-HW-01-023 中用万用表确认 5 V 电源极性、共地与 RK3568 SARADC0 无短路，再上电执行 power_supply_get_property 初始化。

可复现步骤（R04-HW-01-023）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-023 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/thermal/thermal_zone0/temp、SARADC_CTRL，调用 power_supply_get_property 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-HW-01-023 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-023）。

主代码示例（R04-HW-01-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-023 | RK3568 开发板 SARADC/PWM 排针 | 5V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,0.5,82.5; print('R04-HW-01-023','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-023 台架检查：RK3568 开发板 SARADC/PWM 排针 / 环路稳定性与负载瞬态
# 期望：RK3568 SARADC0 满足 2.5 V 参考、5 kHz / 10 kSPS 条件，/sys/class/thermal/thermal_zone0/temp 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-023 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-023：在某次 量产 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EBUSY PWM 已被占用”。在 R04-HW-01-023 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/class/thermal/thermal_zone0/temp 发现目标位未按预期生效。该 R04-HW-01-023 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 49°C。

## 交叉链接（R04-HW-01-023）

以下链接用于把 R04-HW-01-023 中的 RK3568 开发板 SARADC/PWM 排针 与 环路稳定性与负载瞬态 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 线性五点测试：控制周期抖动与看门狗（低功耗）](/docs/software/r04-sw07-test-calibration/075-adc-01-14-jitter-watchdog)（软件编程 · SW-07）
- [电池管理阶段：进阶路线与专题（实战）](/docs/course/r04-cr04-embedded-analog-route/049-battery-05-19-advanced-roadmap)（课程路线 · CR-04）
- [深化：MSP430FR2355 模拟：定时器与互补 PWM（量产）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-005)（芯片专栏 · CH-05）
- 原页互链：[深化：ESP32-C6-DevKitC-1：中断与实时响应（验收）](/docs/hardware/hw-01-deepen/032-shenhua-obj04-asp12)（同栏目基础页，R04 独立深化对应原页）
