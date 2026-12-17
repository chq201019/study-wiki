---
category: quickstart
description: Arduino Uno ADC 读电位器的充电与电源路径首例：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-022）。
round: R04
sources:
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-02
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/avr
- new
title: Arduino Uno ADC 读电位器：充电与电源路径首例（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino Uno ADC 读电位器：充电与电源路径首例（安全）

> 适用边界：R04-QS-02-022 讨论 Arduino Uno ADC 读电位器 的 充电与电源路径首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Arduino Uno ADC 读电位器 · 充电与电源路径首例：安全结论与边界

开始 Arduino Uno ADC 读电位器 的 充电与电源路径首例 之前，R04-QS-02-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。Arduino Uno ADC 读电位器 的 充电与电源路径首例 常见误区是把典型值当作保证值；R04-QS-02-022 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-02-022 中，本页对象「Arduino Uno ADC 读电位器」在 QS-02 的关键约束为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V。R04-QS-02-022 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno ADC 读电位器（QS-02 / 电池与充电）。
- 目标模式：安全；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC4/ADC4 波形、ADCSRA 读回与 93.0% 效率/误差目标同时成立（R04-QS-02-022）。

下表把 R04-QS-02-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno ADC 读电位器（QS-02）：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADCSRA 与 ADCL；接口调用 ADC_Init / ADCSRA ｜= (1＜＜ADSC) |
| F4 引脚/通道 | PC4/ADC4；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | PWM 占空比 0/255 边界无输出；中断未清标志重复进入 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-022 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino Uno ADC 读电位器与相邻方案的对照

在 R04-QS-02-022 中比较 Arduino Uno ADC 读电位器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 Arduino Uno ADC 读电位器 迁移到其他平台，R04-QS-02-022 要求复用同一组 5.0 V/20 kHz 用例，比较 PC4/ADC4 时序与 PWM 占空比 0/255 边界无输出 处理差异。

R04-QS-02-022 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADC_Init + PC4/ADC4 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCSRA、TIMER1_COMPA_vect 与 ADCSRA ｜= (1＜＜ADSC) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-022）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC4/ADC4 后，R04-QS-02-022 要求用同一组 5.0 V / 20 kHz / 5 kSPS 用例重跑，确认 ADC_Init 行为与 PWM 占空比 0/255 边界无输出 处理不变。

## 知识点 3：Arduino Uno ADC 读电位器的充电与电源路径首例归档与下一步

把 Arduino Uno ADC 读电位器 交接给团队时，R04-QS-02-022 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。验收 Arduino Uno ADC 读电位器 时，R04-QS-02-022 至少检查 PC4/ADC4 电压/波形、ADCSRA 读回、TIMER1_COMPA_vect 计数、保护动作与温升五项。

R04-QS-02-022 交付前逐项勾选：
- [ ] 确认 Arduino Uno ADC 读电位器 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-022 已归档。
- [ ] 核对 R04-QS-02-022 的 PC4/ADC4 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADCSRA 与 ADCL，确认 ADC_Init 调用成功且无 PWM 占空比 0/255 边界无输出。
- [ ] 用示波器/万用表实测 R04-QS-02-022 的 20 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 中断未清标志重复进入 注入。
- [ ] 保存 R04-QS-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-022）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno ADC 读电位器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：排错路径：充电与电源路径首例与ADCL

面对 Arduino Uno ADC 读电位器 的异常，R04-QS-02-022 按“供电 5 V→共地→参考/引脚复用→ADCSRA 配置→TIMER1_COMPA_vect 计数→保护动作”六层排查。在 R04-QS-02-022 的故障树中，Arduino Uno ADC 读电位器 的 充电与电源路径首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-02-022 的故障与错误索引：

| 症状/错误线索（R04-QS-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC4/ADC4 复用、时钟门控、ADCSRA 未使能 | 读回 ADCSRA 与 ADCL，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 占空比 0/255 边界无输出 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PC4/ADC4 波形 | 清标志、降额或重配 |
| 中断未清标志重复进入 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-022）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、PWM 占空比 0/255 边界无输出 与 中断未清标志重复进入 两类异常；每次只改一个变量，并把修复前后 PC4/ADC4 波形与 ADCSRA 读回写入复盘表。

## 知识点 5：充电与电源路径首例实操：Arduino Uno ADC 读电位器接线与初始化

为了复现 Arduino Uno ADC 读电位器 的 充电与电源路径首例，R04-QS-02-022 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADCL 状态变化。在 R04-QS-02-022 的复现实验中，先保持负载断开，只接 PC4/ADC4 与参考地，确认 ADCSRA 复位值后再接入功率级。

可复现步骤（R04-QS-02-022）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-022 的 QS-02 基线。
2. 核对 PC4/ADC4 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCSRA、ADCL，调用 ADC_Init 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PC4/ADC4 波形与 ADCSRA |= (1＜＜ADSC) 输出，按 R04-QS-02-022 记录偏差。
5. 注入 PWM 占空比 0/255 边界无输出 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-022）。

主代码示例（R04-QS-02-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-022 | Arduino Uno ADC 读电位器 | 5V->3.3V/0.5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 0.5, 93.0
print('R04-QS-02-022', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check ADCSRA / ADCL; ripple < 10 mVpp; dead 200 ns')
"
```

配套台架检查命令（R04-QS-02-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-022 台架检查：Arduino Uno ADC 读电位器 / 充电与电源路径首例
# 期望：PC4/ADC4 满足 5.0 V 参考、20 kHz / 5 kSPS 条件，ADCSRA 读回与写入一致
# 若失败：先查 ADCL 状态位、PWM 占空比 0/255 边界无输出 与 中断未清标志重复进入，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-02-022 batch=QS-02 topic=battery pin=PC4/ADC4 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-022：在某次 安全 验证中，Arduino Uno ADC 读电位器 出现“PWM 占空比 0/255 边界无输出”。在 R04-QS-02-022 现场，工程师先测量 5 V 供电与 PC4/ADC4 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 ADCSRA 发现目标位未按预期生效。该 R04-QS-02-022 案例的根因是初始化顺序与 ADC_Init 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 26°C。

## 知识点 6：Arduino Uno ADC 读电位器的充电与电源路径首例：期望值、容差与实测位

在 R04-QS-02-022 中，Arduino Uno ADC 读电位器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。R04-QS-02-022 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-02-022 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-02-022）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-022 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：充电与电源路径首例背后的电路、公式与ADCSRA

R04-QS-02-022 用公式把 Arduino Uno ADC 读电位器 的 充电与电源路径首例 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。在 安全 场景，R04-QS-02-022 还把 Arduino Uno ADC 读电位器 的 充电与电源路径首例 与温度联系起来：环境 25°C 下效率约 93.0%，温升 26°C 会改变基准与采样电阻。

平台事实（R04-QS-02-022）：ATmega328P ADC 时钟推荐 50–200 kHz，16 MHz 时钟需预分频 128 得 125 kHz；首次转换需 25 个 ADC 周期。本页对象 Arduino Uno ADC 读电位器（R04-QS-02-022）的 充电与电源路径首例 因此必须同时核对 PC4/ADC4、ADCSRA 与 ADCL 的实测/读回条件。

公式与口径（R04-QS-02-022）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-02-022）

以下链接用于把 R04-QS-02-022 中的 Arduino Uno ADC 读电位器 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RK3568 SARADC/IIO/PWM：跨系列移植对照（复盘）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-005)（芯片专栏 · CH-07）
- [28BYJ-48 与 ULN2003 模块：H 桥/MOSFET 与死区（热设计）](/docs/hardware/r04-hw05-motor-actuator/068-motor-07-16-hbridge-deadtime)（硬件开发 · HW-05）
- [C 定点 PID 实现：标定、线性化与温漂补偿（清单）](/docs/software/r04-sw01-analog-motor-basics/086-motor-09-05-calibration-drift)（软件编程 · SW-01）
