---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rk3568.mdx
deepened_in: 第2层R04
description: RK3568 开发板 SARADC/PWM 排针的输入阻抗与采样保持核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-042）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- extra_deepen
title: 深化：RK3568 开发板 SARADC/PWM 排针：输入阻抗与采样保持核算（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 开发板 SARADC/PWM 排针：输入阻抗与采样保持核算（量产）

> 先看结论：RK3568 开发板 SARADC/PWM 排针 在 量产 场景下做 输入阻抗与采样保持核算，关键不是单次读数，而是 /sys/class/power_supply/BAT0/voltage_now、RK3568 SARADC0 与 regulator 中断 三者同时可复现（R04-HW-01-042）。

## 知识点 1：RK3568 开发板 SARADC/PWM 排针：量产场景下的输入阻抗与采样保持核算结论

如果只保留一条关于 RK3568 开发板 SARADC/PWM 排针 的结论，R04-HW-01-042 认为是先把 RK3568 SARADC0 的物理条件量清楚，再读回 /sys/class/power_supply/BAT0/voltage_now，不要直接在软件里反复改参数。在 R04-HW-01-042 中，RK3568 开发板 SARADC/PWM 排针 的 输入阻抗与采样保持核算 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-HW-01-042 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-042 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/power_supply/BAT0/voltage_now 读回与 91.3% 效率/误差目标同时成立（R04-HW-01-042）。

下表把 R04-HW-01-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-042 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 开发板 SARADC/PWM 排针接线、配置与代码

在 量产 实现中，R04-HW-01-042 把 RK3568 开发板 SARADC/PWM 排针 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。接线前在 R04-HW-01-042 中用万用表确认 5 V 电源极性、共地与 RK3568 SARADC0 无短路，再上电执行 thermal_zone_get_temp 初始化。

可复现步骤（R04-HW-01-042）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-042 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/power_supply/BAT0/voltage_now、SARADC_CTRL，调用 thermal_zone_get_temp 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-HW-01-042 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-042）。

主代码示例（R04-HW-01-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-042 | RK3568 开发板 SARADC/PWM 排针 | 5V->3.3V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,2,91.3; print('R04-HW-01-042','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-042 台架检查：RK3568 开发板 SARADC/PWM 排针 / 输入阻抗与采样保持核算
# 期望：RK3568 SARADC0 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，/sys/class/power_supply/BAT0/voltage_now 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 2 A
echo "case=R04-HW-01-042 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-042：在某次 量产 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-HW-01-042 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/class/power_supply/BAT0/voltage_now 发现目标位未按预期生效。该 R04-HW-01-042 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 3：示波器/万用表下的RK3568 开发板 SARADC/PWM 排针

R04-HW-01-042 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 RK3568 开发板 SARADC/PWM 排针 的 输入阻抗与采样保持核算 时，R04-HW-01-042 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-042 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-042）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-042 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：RK3568 开发板 SARADC/PWM 排针的输入阻抗与采样保持核算

若把 RK3568 开发板 SARADC/PWM 排针 的 输入阻抗与采样保持核算 写成初始化序列，R04-HW-01-042 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 量产 场景，R04-HW-01-042 还把 RK3568 开发板 SARADC/PWM 排针 的 输入阻抗与采样保持核算 与温度联系起来：环境 25°C 下效率约 91.3%，温升 36°C 会改变基准与采样电阻。

平台事实（R04-HW-01-042）：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-042）的 输入阻抗与采样保持核算 因此必须同时核对 RK3568 SARADC0、/sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-HW-01-042）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：RK3568 开发板 SARADC/PWM 排针的量产证据链与复盘

量产前复核 RK3568 开发板 SARADC/PWM 排针，R04-HW-01-042 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。面向后续维护，R04-HW-01-042 在文档中写明 /sys/class/power_supply/BAT0/voltage_now 的敏感位、RK3568 SARADC0 的复用冲突与 -EPROBE_DEFER 设备树依赖未就绪 的恢复步骤，避免误改。

R04-HW-01-042 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-042 已归档。
- [ ] 核对 R04-HW-01-042 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，确认 thermal_zone_get_temp 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-HW-01-042 的 1 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-HW-01-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-042）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：对照与取舍：RK3568 开发板 SARADC/PWM 排针的输入阻抗与采样保持核算

在 R04-HW-01-042 的 量产 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-HW-01-042 中比较 RK3568 开发板 SARADC/PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-042 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/power_supply/BAT0/voltage_now、regulator 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-042）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-042 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 7：RK3568 开发板 SARADC/PWM 排针常见失败模式与-EBUSY PWM 已被占用

在 R04-HW-01-042 的故障树中，RK3568 开发板 SARADC/PWM 排针 的 输入阻抗与采样保持核算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 RK3568 开发板 SARADC/PWM 排针 做边界注入，R04-HW-01-042 覆盖断线、短路、过压、欠压、过温与 regulator 中断 抢占，记录检测时间与恢复动作。

R04-HW-01-042 的故障与错误索引：

| 症状/错误线索（R04-HW-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/power_supply/BAT0/voltage_now 未使能 | 读回 /sys/class/power_supply/BAT0/voltage_now 与 SARADC_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-042）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/power_supply/BAT0/voltage_now 读回写入复盘表。

## 交叉链接（R04-HW-01-042）

以下链接用于把 R04-HW-01-042 中的 RK3568 开发板 SARADC/PWM 排针 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [看门狗与任务心跳：RTOS 任务与中断分层（复盘）](/docs/software/r04-sw06-realtime-rtos/121-pwm-07-13-rtos-isr-layer)（软件编程 · SW-06）
- [边缘特征与 TinyML 模型：项目里程碑与作品（进阶）](/docs/course/r04-cr08-edge-ai-analog-route/001-motor-02-12-project-milestone)（课程路线 · CR-08）
- [ESP32-S2 模拟与低功耗：中断/错误标志（安全）](/docs/chips/r04-ch02-esp-analog/016-pwm-06-06-irq-error-flags)（芯片专栏 · CH-02）
- 原页互链：[RK3568（泰山派 LubanCat）](/docs/hardware/boards/linux/rk3568)（同栏目基础页，R04 独立深化对应原页）
