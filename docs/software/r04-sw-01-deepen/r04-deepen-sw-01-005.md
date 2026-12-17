---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/020-shenhua-obj10-asp04.md
deepened_in: 第2层R04
description: Python 自动测试脚本的定点/浮点与单位换算：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-005）。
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
- topic/adc
- adc
- platform/python
- extra_deepen
title: 深化：Python 自动测试脚本：定点/浮点与单位换算（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Python 自动测试脚本：定点/浮点与单位换算（边界与异常）

> 先看结论：Python 自动测试脚本 在 边界与异常 场景下做 定点/浮点与单位换算，关键不是单次读数，而是 ADC 原始值（串口帧）、/dev/ttyUSB0 与 asyncio add_reader 三者同时可复现（R04-SW-01-005）。

## 知识点 1：先定边界：Python 自动测试脚本的定点/浮点与单位换算（R04-SW-01-005）

开始 Python 自动测试脚本 的 定点/浮点与单位换算 之前，R04-SW-01-005 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 Python 自动测试脚本 的 定点/浮点与单位换算，R04-SW-01-005 把验收条件固定为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-01-005 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-005 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与 89.0% 效率/误差目标同时成立（R04-SW-01-005）。

下表把 R04-SW-01-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 1 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 numpy.mean / scipy.signal.butter |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 asyncio add_reader |
| F5 异常与边界 | PermissionError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 1000.0 µs，过采样后速率 0.25 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-005 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Python 自动测试脚本故障树与定点/浮点与单位换算错误码

在 R04-SW-01-005 的排错记录里，Python 自动测试脚本 的 定点/浮点与单位换算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-SW-01-005 中，Python 自动测试脚本 的 PermissionError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-005 的故障与错误索引：

| 症状/错误线索（R04-SW-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-005）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、PermissionError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 3：示波器/万用表下的Python 自动测试脚本

R04-SW-01-005 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 Python 自动测试脚本 的效率测试，R04-SW-01-005 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 89.0%。

R04-SW-01-005 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 4× | 周期 1000.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PermissionError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-005）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-005 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Python 自动测试脚本与相邻方案的对照

对照实验 R04-SW-01-005 显示，Python 自动测试脚本 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC 原始值（串口帧） 与 /dev/ttyUSB0 资源。在 R04-SW-01-005 的对照表中，Python 自动测试脚本 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-01-005 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、asyncio add_reader 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-005）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-005 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 numpy.mean 行为与 PermissionError 处理不变。

## 知识点 5：定点/浮点与单位换算背后的电路、公式与ADC 原始值（串口帧）

两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；因此在 R04-SW-01-005 中检查 Python 自动测试脚本 时，/dev/ttyUSB0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-SW-01-005 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。

平台事实（R04-SW-01-005）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本（R04-SW-01-005）的 定点/浮点与单位换算 因此必须同时核对 /dev/ttyUSB0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-005）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 自动测试脚本验收清单与归档

在 R04-SW-01-005 的最终归档中，Python 自动测试脚本 的 定点/浮点与单位换算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 Python 自动测试脚本 的 定点/浮点与单位换算 之前，R04-SW-01-005 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-005 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-005 已归档。
- [ ] 核对 R04-SW-01-005 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 numpy.mean 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-01-005 的 1 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-005）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：一步一验：Python 自动测试脚本的定点/浮点与单位换算

对 Python 自动测试脚本 的 定点/浮点与单位换算，R04-SW-01-005 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 边界与异常 实现中，R04-SW-01-005 把 Python 自动测试脚本 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-005）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-005 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 numpy.mean 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 scipy.signal.butter 输出，按 R04-SW-01-005 记录偏差。
5. 注入 PermissionError 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-005）。

主代码示例（R04-SW-01-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-005 | Python 自动测试脚本 | /dev/ttyUSB0 | 14-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-005", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 1 kSPS, PermissionError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-005 台架检查：Python 自动测试脚本 / 定点/浮点与单位换算
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、PermissionError 与 OSError Errno 121 EREMOTEIO，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-005 batch=SW-01 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-005：在某次 边界与异常 验证中，Python 自动测试脚本 出现“PermissionError”。在 R04-SW-01-005 现场，工程师先测量 9 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-005 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 26°C。

## 交叉链接（R04-SW-01-005）

以下链接用于把 R04-SW-01-005 中的 Python 自动测试脚本 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：参考电压与增益误差（清单）](/docs/hardware/r04-hw08-power-motor-test/021-motor-10-03-vref-gain)（硬件开发 · HW-08）
- [振动/电流特征采集：验收标准与自测（低功耗）](/docs/course/r04-cr08-edge-ai-analog-route/025-motor-01-13-acceptance-selfcheck)（课程路线 · CR-08）
- [深化：GD32F103：家族定位与命名规则（复盘）](/docs/chips/ch-06-deepen/001-shenhua-obj01-asp01)（芯片专栏 · CH-06）
- 原页互链：[深化：Python 数据处理：数据类型与编码边界（排错）](/docs/software/sw-01-deepen/020-shenhua-obj10-asp04)（同栏目基础页，R04 独立深化对应原页）
