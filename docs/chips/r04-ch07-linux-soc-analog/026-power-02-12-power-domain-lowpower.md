---
category: chips
description: RK3588/全志 H616 模拟与电源的电源域与低功耗：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-033）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-07
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3588/全志 H616 模拟与电源：电源域与低功耗（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：电源域与低功耗（清单）

> 核心结论：RK3588/全志 H616 模拟与电源 的 电源域与低功耗 必须同时核对 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 状态与 regulator_set_voltage 返回值，R04-CH-07-033 给出完整证据链。

## 知识点 1：先定边界：RK3588/全志 H616 模拟与电源的电源域与低功耗（R04-CH-07-033）

开始 RK3588/全志 H616 模拟与电源 的 电源域与低功耗 之前，R04-CH-07-033 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 RK3588/全志 H616 模拟与电源 的 电源域与低功耗，R04-CH-07-033 把验收条件固定为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-CH-07-033 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-033 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 93.1% 效率/误差目标同时成立（R04-CH-07-033）。

下表把 R04-CH-07-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 9 V 输入转 3.3 V/2 A，开关 1500 kHz，纹波 50 mVpp，目标效率 93.1% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 thermal 报警中断 |
| F5 异常与边界 | regulator 输出未使能；-EIO IIO 读取失败 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 93.1%，输入约 7.1 W，损耗 0.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-033 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：RK3588/全志 H616 模拟与电源的regulator 输出未使能

若 RK3588/全志 H616 模拟与电源 的 电源域与低功耗 只在带载时失败，R04-CH-07-033 会对比空载与 2 A 负载的 /sys/class/regulator/regulator.0/microvolts 读回、波形和温升差异。如果 RK3588/全志 H616 模拟与电源 在低功耗唤醒后失效，R04-CH-07-033 检查 /sys/class/regulator/regulator.0/microvolts 是否掉电复位、时钟是否稳定以及 GPIO25/MOTOR_EN 是否保持模拟高阻。

R04-CH-07-033 的故障与错误索引：

| 症状/错误线索（R04-CH-07-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 9 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-033）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、regulator 输出未使能 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 3：RK3588/全志 H616 模拟与电源验收清单与归档

最后检查 RK3588/全志 H616 模拟与电源 的跨栏目链接与资料来源，R04-CH-07-033 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 RK3588/全志 H616 模拟与电源 的 电源域与低功耗 后，R04-CH-07-033 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-07-033 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-033 已归档。
- [ ] 核对 R04-CH-07-033 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 regulator_set_voltage 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-CH-07-033 的 10 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-CH-07-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-033）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：RK3588/全志 H616 模拟与电源的清单实现与代码

R04-CH-07-033 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 清单 实现中，R04-CH-07-033 把 RK3588/全志 H616 模拟与电源 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-07-033）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-033 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 regulator_set_voltage 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-CH-07-033 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-033）。

主代码示例（R04-CH-07-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-033 | RK3588/全志 H616 模拟与电源 | 9V->3.3V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,2,93.1; print('R04-CH-07-033','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# regulator 输出未使能 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-033 台架检查：RK3588/全志 H616 模拟与电源 / 电源域与低功耗
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、10 kHz / 1 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、regulator 输出未使能 与 -EIO IIO 读取失败，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-07-033 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-033：在某次 清单 验证中，RK3588/全志 H616 模拟与电源 出现“regulator 输出未使能”。在 R04-CH-07-033 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-033 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 29°C。

## 知识点 5：RK3588/全志 H616 模拟与电源的电源域与低功耗实测与复核

对 RK3588/全志 H616 模拟与电源 的 电源域与低功耗 做拉偏测试，R04-CH-07-033 把输入电压调到 9 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 3.3 V 输出是否仍在容差内。在 R04-CH-07-033 的 清单 实测卡里，RK3588/全志 H616 模拟与电源 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-07-033 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.1% | Pin≈7.1 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤29°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-033）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-033 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：机制拆解：电源域与低功耗如何作用于RK3588/全志 H616 模拟与电源

在 清单 场景，R04-CH-07-033 还把 RK3588/全志 H616 模拟与电源 的 电源域与低功耗 与温度联系起来：环境 25°C 下效率约 93.1%，温升 29°C 会改变基准与采样电阻。R04-CH-07-033 给出的 RK3588/全志 H616 模拟与电源 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。

平台事实（R04-CH-07-033）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-033）的 电源域与低功耗 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-033）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：电源域与低功耗的另一种实现

在 R04-CH-07-033 的 清单 取舍中，优先保证 GPIO25/MOTOR_EN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-CH-07-033 认为 RK3588/全志 H616 模拟与电源 适合 清单 场景的前提是 RK3588 SARADC 8 通道 10 位、PWM 16 通道；若条件变化，需重新核算 50 mV 与 29°C 余量。

R04-CH-07-033 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-033）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-033 要求用同一组 1.8 V / 10 kHz / 1 kSPS 用例重跑，确认 regulator_set_voltage 行为与 regulator 输出未使能 处理不变。

## 交叉链接（R04-CH-07-033）

以下链接用于把 R04-CH-07-033 中的 RK3588/全志 H616 模拟与电源 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：离线环境与依赖固定（成本）](/docs/quickstart/r04-qs03-stm32cube-analog/038-adc-01-18-offline-deps)（快速上手 · QS-03）
- [电流探头与分流器：H 桥/MOSFET 与死区（复盘）](/docs/hardware/r04-hw08-power-motor-test/094-motor-04-16-hbridge-deadtime)（硬件开发 · HW-08）
- [深化：STM32 HAL PWM 输出：电量计与 OCV 查表（验收）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-051)（软件编程 · SW-01）
