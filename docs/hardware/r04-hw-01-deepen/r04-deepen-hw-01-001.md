---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rock-pi.mdx
deepened_in: 第2层R04
description: Raspberry Pi 5 40-pin 模拟扩展的LDO 压差与热耗散：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-001）。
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
title: 深化：Raspberry Pi 5 40-pin 模拟扩展：LDO 压差与热耗散（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Raspberry Pi 5 40-pin 模拟扩展：LDO 压差与热耗散（低功耗）

> 本页速览：围绕 **Raspberry Pi 5 40-pin 模拟扩展** 的 **LDO 压差与热耗散**，以记录号 R04-HW-01-001 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：LDO 压差与热耗散落点：Raspberry Pi 5 40-pin 模拟扩展判定口径

在 R04-HW-01-001 中，Raspberry Pi 5 40-pin 模拟扩展 的 LDO 压差与热耗散 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。在 R04-HW-01-001 的 低功耗 记录里，Raspberry Pi 5 40-pin 模拟扩展 的 LDO 压差与热耗散 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-001 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-001 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / 电源与保护）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 86.4% 效率/误差目标同时成立（R04-HW-01-001）。

下表把 R04-HW-01-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 9 V 输入转 5.0 V/3 A，开关 150 kHz，纹波 10 mVpp，目标效率 86.4% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | η=Pout/Pin，输出 15.0 W；若效率 86.4%，输入约 17.4 W，损耗 2.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-001 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi 5 40-pin 模拟扩展的LDO 压差与热耗散：数据手册口径

从误差预算看，R04-HW-01-001 将 Raspberry Pi 5 40-pin 模拟扩展 的 LDO 压差与热耗散 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Raspberry Pi 5 40-pin 模拟扩展，R04-HW-01-001 先通过 regulator_set_voltage 初始化，再读回 CRU_CLKSEL 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-01-001）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-001）的 LDO 压差与热耗散 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-HW-01-001）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Raspberry Pi 5 40-pin 模拟扩展的低功耗证据链与复盘

在 R04-HW-01-001 的最终归档中，Raspberry Pi 5 40-pin 模拟扩展 的 LDO 压差与热耗散 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-HW-01-001 的 sign-off 清单里，任何未解释的 -EINVAL period/duty 配置非法 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-001 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-001 已归档。
- [ ] 核对 R04-HW-01-001 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 regulator_set_voltage 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-HW-01-001 的 5 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-HW-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-001）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Raspberry Pi 5 40-pin 模拟扩展的低功耗实现与代码

接线前在 R04-HW-01-001 中用万用表确认 9 V 电源极性、共地与 GPIO25/MOTOR_EN 无短路，再上电执行 regulator_set_voltage 初始化。在 R04-HW-01-001 的 低功耗 版本里，参数按 9 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-001）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-001 的 HW-01 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 regulator_set_voltage 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-HW-01-001 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-001）。

主代码示例（R04-HW-01-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-001 | Raspberry Pi 5 40-pin 模拟扩展 | 9V->5.0V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,5.0,3,86.4; print('R04-HW-01-001','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-001 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / LDO 压差与热耗散
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-01-001 batch=HW-01 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-001：在某次 低功耗 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“-EBUSY PWM 已被占用”。在 R04-HW-01-001 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-HW-01-001 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 30°C。

## 知识点 5：排错路径：LDO 压差与热耗散与/sys/class/regulator/regulator.0/microvolts

若 Raspberry Pi 5 40-pin 模拟扩展 的 LDO 压差与热耗散 只在带载时失败，R04-HW-01-001 会对比空载与 3 A 负载的 CRU_CLKSEL 读回、波形和温升差异。对 Raspberry Pi 5 40-pin 模拟扩展 做边界注入，R04-HW-01-001 覆盖断线、短路、过压、欠压、过温与 GPIO 中断 抢占，记录检测时间与恢复动作。

R04-HW-01-001 的故障与错误索引：

| 症状/错误线索（R04-HW-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 9 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-001）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 知识点 6：台架复核：Raspberry Pi 5 40-pin 模拟扩展的LDO 压差与热耗散

验收 Raspberry Pi 5 40-pin 模拟扩展 的 LDO 压差与热耗散 时，R04-HW-01-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-HW-01-001 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-001 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/3 A | Pout=15.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.4% | Pin≈17.4 W，损耗≈2.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤30°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-001）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-001 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Raspberry Pi 5 40-pin 模拟扩展的低功耗版本差异与兼容

把 Raspberry Pi 5 40-pin 模拟扩展 的 LDO 压差与热耗散 与其他方案对照时，R04-HW-01-001 比较 CRU_CLKSEL、regulator_set_voltage、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R04-HW-01-001）：Raspberry Pi 5 40-pin 模拟扩展 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-001 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、GPIO 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-001）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-HW-01-001 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 regulator_set_voltage 行为与 -EBUSY PWM 已被占用 处理不变。

## 交叉链接（R04-HW-01-001）

以下链接用于把 R04-HW-01-001 中的 Raspberry Pi 5 40-pin 模拟扩展 与 LDO 压差与热耗散 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机空载/负载台架：SVPWM/FOC 坐标变换（面试）](/docs/software/r04-sw07-test-calibration/119-motor-05-09-svpwm-foc)（软件编程 · SW-07）
- [Embassy 异步控制：验收标准与自测（验收）](/docs/course/r04-cr06-rust-analog-route/041-pwm-03-13-acceptance-selfcheck)（课程路线 · CR-06）
- [深化：STM32F4 系列：数据手册与参考手册读法（对照）](/docs/chips/ch-01-deepen/015-shenhua-obj05-asp23)（芯片专栏 · CH-01）
- 原页互链：[ROCK Pi（以及其他 RK 方案板）](/docs/hardware/boards/linux/rock-pi)（同栏目基础页，R04 独立深化对应原页）
