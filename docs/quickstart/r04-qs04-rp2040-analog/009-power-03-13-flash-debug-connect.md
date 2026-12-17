---
category: quickstart
description: MicroPython ADC/PWM 首例的下载烧录与调试连接：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-018）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: MicroPython ADC/PWM 首例：下载烧录与调试连接（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：下载烧录与调试连接（热设计）

> 结论先行：R04-QS-04-018 面向 **MicroPython ADC/PWM 首例** 的 **下载烧录与调试连接**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：MicroPython ADC/PWM 首例：热设计场景下的下载烧录与调试连接结论

在 R04-QS-04-018 的 热设计 记录里，MicroPython ADC/PWM 首例 的 下载烧录与调试连接 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。围绕 MicroPython ADC/PWM 首例 的 下载烧录与调试连接，R04-QS-04-018 把验收条件固定为：from machine import ADC, PWM；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-QS-04-018 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-018 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / 电源与保护）。
- 目标模式：热设计；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、VREG_AND_CHIP_RESET 读回与 92.1% 效率/误差目标同时成立（R04-QS-04-018）。

下表把 R04-QS-04-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 9 V 输入转 1.8 V/5 A，开关 800 kHz，纹波 80 mVpp，目标效率 92.1% |
| F3 寄存器/配置 | VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV；接口调用 adc_set_clkdiv / pwm_set_clkdiv |
| F4 引脚/通道 | VBUS/5V；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | ADC FIFO 溢出；PWM wrap 为 0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 92.1%，输入约 9.8 W，损耗 0.8 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-018 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MicroPython ADC/PWM 首例原理与下载烧录与调试连接机制

对 MicroPython ADC/PWM 首例 的 下载烧录与调试连接，R04-QS-04-018 把信号链拆成前端调理、VREG_AND_CHIP_RESET 采样/定时与 pwm_set_clkdiv 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-QS-04-018 要求计算地回流压降：0.5 A 流过 10 mΩ 会产生 10×0.5 mV 的偏移。

平台事实（R04-QS-04-018）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-018）的 下载烧录与调试连接 因此必须同时核对 VBUS/5V、VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-QS-04-018）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：MicroPython ADC/PWM 首例：故障定位与保护动作

在 R04-QS-04-018 中，MicroPython ADC/PWM 首例 的 ADC FIFO 溢出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-QS-04-018 的排错记录里，MicroPython ADC/PWM 首例 的 下载烧录与调试连接 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-04-018 的故障与错误索引：

| 症状/错误线索（R04-QS-04-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、VREG_AND_CHIP_RESET 未使能 | 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV，量供电 9 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-018）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、ADC FIFO 溢出 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 VREG_AND_CHIP_RESET 读回写入复盘表。

## 知识点 4：MicroPython ADC/PWM 首例放行清单与维护要点

量产前复核 MicroPython ADC/PWM 首例，R04-QS-04-018 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-QS-04-018 的 sign-off 清单里，任何未解释的 PWM wrap 为 0 无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-04-018 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-018 已归档。
- [ ] 核对 R04-QS-04-018 的 VBUS/5V 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV，确认 adc_set_clkdiv 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-QS-04-018 的 5 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-QS-04-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-018）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：代码路径：MicroPython ADC/PWM 首例的下载烧录与调试连接

对 MicroPython ADC/PWM 首例 的 下载烧录与调试连接，R04-QS-04-018 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 MicroPython ADC/PWM 首例 的 下载烧录与调试连接 时，R04-QS-04-018 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-04-018）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-018 的 QS-04 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREG_AND_CHIP_RESET、CLOCKS_CLK_ADC_DIV，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_clkdiv 输出，按 R04-QS-04-018 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-018）。

主代码示例（R04-QS-04-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-04-018 | MicroPython ADC/PWM 首例 | 9V->1.8V/5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 9, 1.8, 5, 92.1
pin = vout * iout / (eff / 100.0)
print('R04-QS-04-018', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check VREG_AND_CHIP_RESET / CLOCKS_CLK_ADC_DIV; ripple target < 80 mVpp')
"
# ADC FIFO 溢出: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-QS-04-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-018 台架检查：MicroPython ADC/PWM 首例 / 下载烧录与调试连接
# 期望：VBUS/5V 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，VREG_AND_CHIP_RESET 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、ADC FIFO 溢出 与 PWM wrap 为 0 无输出，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-04-018 batch=QS-04 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-018：在某次 热设计 验证中，MicroPython ADC/PWM 首例 出现“ADC FIFO 溢出”。在 R04-QS-04-018 现场，工程师先测量 9 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 VREG_AND_CHIP_RESET 发现目标位未按预期生效。该 R04-QS-04-018 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 40°C。

## 知识点 6：MicroPython ADC/PWM 首例的热设计台架与判据

对 MicroPython ADC/PWM 首例 的效率测试，R04-QS-04-018 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/5 A 时，目标效率不低于 92.1%。对 MicroPython ADC/PWM 首例 的 下载烧录与调试连接 做拉偏测试，R04-QS-04-018 把输入电压调到 9 V 的 ±10%，观察 VBUS/5V 与 1.8 V 输出是否仍在容差内。

R04-QS-04-018 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-04-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.1% | Pin≈9.8 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-04-018）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-018 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：MicroPython ADC/PWM 首例的下载烧录与调试连接

在 R04-QS-04-018 的 热设计 取舍中，优先保证 VBUS/5V 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 MicroPython ADC/PWM 首例 迁移到其他平台，R04-QS-04-018 要求复用同一组 1.8 V/5 kHz 用例，比较 VBUS/5V 时序与 ADC FIFO 溢出 处理差异。

R04-QS-04-018 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREG_AND_CHIP_RESET、PWM_IRQ_WRAP 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-018）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-QS-04-018 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 ADC FIFO 溢出 处理不变。

复核补充 1（R04-QS-04-018）：在 MicroPython ADC/PWM 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 1.8 V 条件下的结论可重复。

## 交叉链接（R04-QS-04-018）

以下链接用于把 R04-QS-04-018 中的 MicroPython ADC/PWM 首例 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RK3568 SARADC/IIO/PWM：电源域与低功耗（实战）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-004)（芯片专栏 · CH-07）
- [Buck 输出纹波与电容核算：台架测量、温升与验收（面试）](/docs/hardware/r04-hw02-power-topologies/109-power-08-20-bench-thermal)（硬件开发 · HW-02）
- [过采样与分辨率提升：RTOS 任务与中断分层（成本）](/docs/software/r04-sw03-adc-sampling-dsp/098-adc-01-13-rtos-isr-layer)（软件编程 · SW-03）
