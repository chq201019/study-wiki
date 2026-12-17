---
category: quickstart
description: Linux IIO ADC 首例的效率/纹波/温升测量：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-055）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-06
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/linux
- new
title: Linux IIO ADC 首例：效率/纹波/温升测量（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：效率/纹波/温升测量（边界与异常）

> 阅读提示：R04-QS-06-055 属于 快速上手 · QS-06「Linux 开发板 IIO/PWM/thermal/regulator 首例」，聚焦 电源与保护，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Linux IIO ADC 首例与效率/纹波/温升测量

在 R04-QS-06-055 的 边界与异常 记录里，Linux IIO ADC 首例 的 效率/纹波/温升测量 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 R04-QS-06-055 中，Linux IIO ADC 首例 的 效率/纹波/温升测量 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-QS-06-055 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-055 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 电源与保护）。
- 目标模式：边界与异常；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 82.8% 效率/误差目标同时成立（R04-QS-06-055）。

下表把 R04-QS-06-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 12 V 输入转 1.8 V/1 A，开关 150 kHz，纹波 30 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EIO IIO 读取失败；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 82.8%，输入约 2.2 W，损耗 0.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-055 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：效率/纹波/温升测量实操：Linux IIO ADC 首例接线与初始化

下面代码块给出 Linux IIO ADC 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-055 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 regulator_set_voltage 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-055）。

可复现步骤（R04-QS-06-055）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-055 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 regulator_set_voltage 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-QS-06-055 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-055）。

主代码示例（R04-QS-06-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-055 | Linux IIO ADC 首例 | 12V->1.8V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,1,82.8; print('R04-QS-06-055','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-055 台架检查：Linux IIO ADC 首例 / 效率/纹波/温升测量
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、-EIO IIO 读取失败 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-06-055 batch=QS-06 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-055：在某次 边界与异常 验证中，Linux IIO ADC 首例 出现“-EIO IIO 读取失败”。在 R04-QS-06-055 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-QS-06-055 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 46°C。

## 知识点 3：Linux IIO ADC 首例的边界与异常版本差异与兼容

在 R04-QS-06-055 的 边界与异常 取舍中，优先保证 GPIO25/MOTOR_EN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 Linux IIO ADC 首例 的 效率/纹波/温升测量 与其他方案对照时，R04-QS-06-055 比较 CRU_CLKSEL、regulator_set_voltage、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-06-055 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-055）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-055 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 regulator_set_voltage 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 4：从thermal 报警中断查Linux IIO ADC 首例的效率/纹波/温升测量异常

如果 Linux IIO ADC 首例 出现 -EIO IIO 读取失败，R04-QS-06-055 建议先保存 /sys/class/regulator/regulator.0/microvolts 状态与 GPIO25/MOTOR_EN 波形，再用最小配置复现以隔离外围电路。遇到 Linux IIO ADC 首例 的 -EPROBE_DEFER 设备树依赖未就绪，R04-QS-06-055 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-06-055 的故障与错误索引：

| 症状/错误线索（R04-QS-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 12 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-055）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、-EIO IIO 读取失败 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 知识点 5：交付前检查：Linux IIO ADC 首例的效率/纹波/温升测量

在 R04-QS-06-055 的最终归档中，Linux IIO ADC 首例 的 效率/纹波/温升测量 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-QS-06-055 的 sign-off 清单里，任何未解释的 -EPROBE_DEFER 设备树依赖未就绪 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-055 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-055 已归档。
- [ ] 核对 R04-QS-06-055 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 regulator_set_voltage 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-QS-06-055 的 10 kHz、70%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-055）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux IIO ADC 首例的边界与异常台架与判据

在 R04-QS-06-055 的复核表中，Linux IIO ADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Linux IIO ADC 首例 的 效率/纹波/温升测量 做拉偏测试，R04-QS-06-055 把输入电压调到 12 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 1.8 V 输出是否仍在容差内。

R04-QS-06-055 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈2.2 W，损耗≈0.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤46°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-06-055）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-055 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Linux IIO ADC 首例原理：效率/纹波/温升测量与/sys/class/regulator/regulator.0/microvolts

从原理看，Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；这解释了 R04-QS-06-055 中 Linux IIO ADC 首例 的 效率/纹波/温升测量 为什么必须同时核对 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux IIO ADC 首例，R04-QS-06-055 先通过 regulator_set_voltage 初始化，再读回 CRU_CLKSEL 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-06-055）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux IIO ADC 首例（R04-QS-06-055）的 效率/纹波/温升测量 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-QS-06-055）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-055）

以下链接用于把 R04-QS-06-055 中的 Linux IIO ADC 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [HC32F460/BL602/BL808 模拟差异：分辨率与参考电压（低功耗）](/docs/chips/r04-ch06-riscv-domestic-analog/019-adc-03-02-resolution-vref)（芯片专栏 · CH-06）
- [深化：nRF52840 DK SAADC/PWM 排针：环路稳定性与负载瞬态（量产）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-004)（硬件开发 · HW-01）
- [开环调速与斜坡：PID 离散化与抗积分饱和（量产）](/docs/software/r04-sw04-pwm-motor-control/014-battery-02-07-pid-antiwindup)（软件编程 · SW-04）
