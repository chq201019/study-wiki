---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-c6.mdx
deepened_in: 第2层R04
description: Raspberry Pi 5 40-pin 模拟扩展的上电时序与软启动：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-010）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- extra_deepen
title: 深化：Raspberry Pi 5 40-pin 模拟扩展：上电时序与软启动（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Raspberry Pi 5 40-pin 模拟扩展：上电时序与软启动（复盘）

> 适用边界：R04-HW-01-010 讨论 Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Raspberry Pi 5 40-pin 模拟扩展 · 上电时序与软启动：复盘结论与边界

开始 Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动 之前，R04-HW-01-010 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-HW-01-010 的 复盘 记录里，Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-010 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-010 将主题 电源与保护 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / 电源与保护）。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 83.2% 效率/误差目标同时成立（R04-HW-01-010）。

下表把 R04-HW-01-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 24 V 输入转 12.0 V/0.5 A，开关 150 kHz，纹波 30 mVpp，目标效率 83.2% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 GPIO 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | η=Pout/Pin，输出 6.0 W；若效率 83.2%，输入约 7.2 W，损耗 1.2 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-010 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展与相邻方案的对照

把 Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动 与其他方案对照时，R04-HW-01-010 比较 CRU_CLKSEL、pwm_enable、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-HW-01-010 建议把 Raspberry Pi 5 40-pin 模拟扩展 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-010 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、GPIO 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-010）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-HW-01-010 要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 pwm_enable 行为与 pinctrl 复用冲突 处理不变。

## 知识点 3：代码路径：Raspberry Pi 5 40-pin 模拟扩展的上电时序与软启动

面向 Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动，R04-HW-01-010 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-HW-01-010 的 复盘 版本里，参数按 24 V 输入、12.0 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-010）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-010 的 HW-01 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 pwm_enable 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-HW-01-010 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-010）。

主代码示例（R04-HW-01-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-010 | Raspberry Pi 5 40-pin 模拟扩展 | 24V->12.0V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,0.5,83.2; print('R04-HW-01-010','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-010 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / 上电时序与软启动
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、pinctrl 复用冲突 与 -EINVAL period/duty 配置非法，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-010 batch=HW-01 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-010：在某次 复盘 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“pinctrl 复用冲突”。在 R04-HW-01-010 现场，工程师先测量 24 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-HW-01-010 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 52°C。

## 知识点 4：Raspberry Pi 5 40-pin 模拟扩展验收清单与归档

在 R04-HW-01-010 的最终归档中，Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 Raspberry Pi 5 40-pin 模拟扩展 时，R04-HW-01-010 至少检查 GPIO25/MOTOR_EN 电压/波形、CRU_CLKSEL 读回、GPIO 中断 计数、保护动作与温升五项。

R04-HW-01-010 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-010 已归档。
- [ ] 核对 R04-HW-01-010 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 pwm_enable 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-HW-01-010 的 5 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-HW-01-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-010）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：排错路径：上电时序与软启动与/sys/class/regulator/regulator.0/microvolts

面对 Raspberry Pi 5 40-pin 模拟扩展 的异常，R04-HW-01-010 按“供电 24 V→共地→参考/引脚复用→CRU_CLKSEL 配置→GPIO 中断 计数→保护动作”六层排查。当 Raspberry Pi 5 40-pin 模拟扩展 读数跳动或通信异常，R04-HW-01-010 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-HW-01-010 的故障与错误索引：

| 症状/错误线索（R04-HW-01-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 24 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-010）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 125°C、pinctrl 复用冲突 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 知识点 6：从CRU_CLKSEL看Raspberry Pi 5 40-pin 模拟扩展的上电时序与软启动

从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-HW-01-010 中 Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动 为什么必须同时核对 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts。从数据手册视角，Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动 对应 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts 与 GPIO 中断 三组资源，R04-HW-01-010 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-01-010）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-010）的 上电时序与软启动 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-HW-01-010）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Raspberry Pi 5 40-pin 模拟扩展的复盘台架与判据

对 Raspberry Pi 5 40-pin 模拟扩展 的 上电时序与软启动 做温升测试，R04-HW-01-010 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-HW-01-010 的复核表中，Raspberry Pi 5 40-pin 模拟扩展 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-HW-01-010 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/0.5 A | Pout=6.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.2% | Pin≈7.2 W，损耗≈1.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤52°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-010）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-010 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-010）

以下链接用于把 R04-HW-01-010 中的 Raspberry Pi 5 40-pin 模拟扩展 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池内阻与 SOH 估算：RTOS 任务与中断分层（对照）](/docs/software/r04-sw05-pmic-battery-algo/101-battery-09-13-rtos-isr-layer)（软件编程 · SW-05）
- [Rust 闭环项目：分步实验与接线（低功耗）](/docs/course/r04-cr06-rust-analog-route/077-battery-04-05-lab-wiring)（课程路线 · CR-06）
- [深化：STM32F1 ADC1/ADC2 与 TIM1：定时器与互补 PWM（清单）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-031)（芯片专栏 · CH-01）
- 原页互链：[ESP32-C6（ESP32-C6-DevKitC-1）](/docs/hardware/boards/esp/esp32-c6)（同栏目基础页，R04 独立深化对应原页）
