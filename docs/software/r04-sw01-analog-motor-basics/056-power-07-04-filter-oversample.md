---
category: software
description: Python 串口采集与实时绘图的滤波与过采样实现：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-116）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/python
- new
title: Python 串口采集与实时绘图：滤波与过采样实现（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 串口采集与实时绘图：滤波与过采样实现（热设计）

> 先看结论：Python 串口采集与实时绘图 在 热设计 场景下做 滤波与过采样实现，关键不是单次读数，而是 CSV 列定义、/dev/ttyUSB0 与 select/poll fd 三者同时可复现（R04-SW-01-116）。

## 知识点 1：Python 串口采集与实时绘图的热设计结论与滤波与过采样实现前提

把 Python 串口采集与实时绘图 用于 热设计 场景前，R04-SW-01-116 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。开始 Python 串口采集与实时绘图 的 滤波与过采样实现 之前，R04-SW-01-116 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-116 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-116 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 电源与保护）。
- 目标模式：热设计；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、CSV 列定义 读回与 83.2% 效率/误差目标同时成立（R04-SW-01-116）。

下表把 R04-SW-01-116 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 12 V 输入转 1.8 V/2 A，开关 1200 kHz，纹波 10 mVpp，目标效率 83.2% |
| F3 寄存器/配置 | CSV 列定义 与 电压/电流遥测帧；接口调用 time.monotonic_ns / struct.unpack |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | FloatingPointError；struct.error |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 83.2%，输入约 4.3 W，损耗 0.7 W |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-116 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：Python 串口采集与实时绘图的滤波与过采样实现

面向 Python 串口采集与实时绘图 的 滤波与过采样实现，R04-SW-01-116 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 Python 串口采集与实时绘图 的 滤波与过采样实现，R04-SW-01-116 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-116）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-116 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CSV 列定义、电压/电流遥测帧，调用 time.monotonic_ns 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 struct.unpack 输出，按 R04-SW-01-116 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-116）。

主代码示例（R04-SW-01-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-116 | Python 串口采集与实时绘图 | 12V->1.8V/2A | 1200 kHz
vin, vout, iout, eff, ripple = 12, 1.8, 2, 83.2, 10
pout = vout * iout
pin = pout / (eff / 100)
print("R04-SW-01-116", "pout_W", round(pout, 2), "pin_W", round(pin, 2), "loss_W", round(pin - pout, 2))
print("ripple_limit_mVpp", ripple, "temp_rise_C", 54, "check", "CSV 列定义", "电压/电流遥测帧")
# 用 pyserial/万用表记录 FloatingPointError 与恢复过程
```

配套台架检查命令（R04-SW-01-116，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-116 台架检查：Python 串口采集与实时绘图 / 滤波与过采样实现
# 期望：/dev/ttyUSB0 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，CSV 列定义 读回与写入一致
# 若失败：先查 电压/电流遥测帧 状态位、FloatingPointError 与 struct.error，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-01-116 batch=SW-01 topic=power pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-116：在某次 热设计 验证中，Python 串口采集与实时绘图 出现“FloatingPointError”。在 R04-SW-01-116 现场，工程师先测量 12 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 CSV 列定义 发现目标位未按预期生效。该 R04-SW-01-116 案例的根因是初始化顺序与 time.monotonic_ns 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 54°C。

## 知识点 3：移植视角：滤波与过采样实现的另一种实现

与纯软件滤波相比，R04-SW-01-116 指出 Python 串口采集与实时绘图 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-01-116 建议把 Python 串口采集与实时绘图 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-116 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + time.monotonic_ns + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CSV 列定义、select/poll fd 与 struct.unpack 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-116）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-116 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 time.monotonic_ns 行为与 FloatingPointError 处理不变。

## 知识点 4：Python 串口采集与实时绘图的热设计证据链与复盘

在 R04-SW-01-116 的 sign-off 清单里，任何未解释的 struct.error 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-SW-01-116 在文档中写明 CSV 列定义 的敏感位、/dev/ttyUSB0 的复用冲突与 FloatingPointError 的恢复步骤，避免误改。

R04-SW-01-116 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-116 已归档。
- [ ] 核对 R04-SW-01-116 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CSV 列定义 与 电压/电流遥测帧，确认 time.monotonic_ns 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-01-116 的 20 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 struct.error 注入。
- [ ] 保存 R04-SW-01-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-116）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Python 串口采集与实时绘图的滤波与过采样实现：数据手册口径

从误差预算看，R04-SW-01-116 将 Python 串口采集与实时绘图 的 滤波与过采样实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 Python 串口采集与实时绘图 的 滤波与过采样实现，R04-SW-01-116 把信号链拆成前端调理、CSV 列定义 采样/定时与 struct.unpack 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-116）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 串口采集与实时绘图（R04-SW-01-116）的 滤波与过采样实现 因此必须同时核对 /dev/ttyUSB0、CSV 列定义 与 电压/电流遥测帧 的实测/读回条件。

公式与口径（R04-SW-01-116）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 串口采集与实时绘图的滤波与过采样实现边界与恢复

如果 Python 串口采集与实时绘图 出现 FloatingPointError，R04-SW-01-116 建议先保存 电压/电流遥测帧 状态与 /dev/ttyUSB0 波形，再用最小配置复现以隔离外围电路。对 Python 串口采集与实时绘图 做边界注入，R04-SW-01-116 覆盖断线、短路、过压、欠压、过温与 select/poll fd 抢占，记录检测时间与恢复动作。

R04-SW-01-116 的故障与错误索引：

| 症状/错误线索（R04-SW-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、CSV 列定义 未使能 | 读回 CSV 列定义 与 电压/电流遥测帧，量供电 12 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| struct.error | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-116）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、FloatingPointError 与 struct.error 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 CSV 列定义 读回写入复盘表。

## 知识点 7：Python 串口采集与实时绘图的滤波与过采样实现实测与复核

在 R04-SW-01-116 中，Python 串口采集与实时绘图 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 Python 串口采集与实时绘图 的 滤波与过采样实现 时，R04-SW-01-116 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-116 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.2% | Pin≈4.3 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-01-116）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-116 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-116 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-116）

以下链接用于把 R04-SW-01-116 中的 Python 串口采集与实时绘图 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MP1584EN 同步 Buck：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw02-power-topologies/103-power-02-06-divider-shunt)（硬件开发 · HW-02）
- [电源不起振台架排查：面试题与工程复盘](/docs/course/r04-cr09-project-troubleshoot-route/039-power-01-20-interview-review)（课程路线 · CR-09）
- [ESP32-C3 ADC 与低功耗：电源域与低功耗（边界与异常）](/docs/chips/r04-ch02-esp-analog/050-power-03-12-power-domain-lowpower)（芯片专栏 · CH-02）
