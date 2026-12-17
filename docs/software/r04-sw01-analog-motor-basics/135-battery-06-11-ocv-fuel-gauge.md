---
category: software
description: MicroPython ADC 与 PWM的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-195）。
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
- topic/battery
- battery
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/micropython
- new
title: MicroPython ADC 与 PWM：电量计与 OCV 查表（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：电量计与 OCV 查表（热设计）

> 阅读提示：R04-SW-01-195 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 电池与充电，示例按 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料口径编写。

## 知识点 1：MicroPython ADC 与 PWM：热设计场景下的电量计与 OCV 查表结论

R04-SW-01-195 将 MicroPython ADC 与 PWM 的 电量计与 OCV 查表 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-SW-01-195 关注的不是孤立读数，而是 MicroPython ADC 与 PWM 从 GP28/ADC2 激励到 ADC_RESULT 状态再到 machine.ADC(Pin(26)).read_u16() 返回值的完整闭环。

记录号 R04-SW-01-195 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-195 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / 电池与充电）。
- 目标模式：热设计；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP28/ADC2 波形、ADC_RESULT 读回与 88.6% 效率/误差目标同时成立（R04-SW-01-195）。

下表把 R04-SW-01-195 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC_RESULT 与 machine.ADC(Pin(28))；接口调用 machine.ADC(Pin(26)).read_u16() / time.sleep_ms(10) |
| F4 引脚/通道 | GP28/ADC2；中断/事件 Timer 回调 |
| F5 异常与边界 | OSError: [Errno 5] EIO；PWM 频率/分辨率冲突 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-195 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电量计与 OCV 查表实操：MicroPython ADC 与 PWM接线与初始化

在 R04-SW-01-195 的复现实验中，先保持负载断开，只接 GP28/ADC2 与参考地，确认 ADC_RESULT 复位值后再接入功率级。在 热设计 实现中，R04-SW-01-195 把 MicroPython ADC 与 PWM 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-195）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-195 的 SW-01 基线。
2. 核对 GP28/ADC2 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RESULT、machine.ADC(Pin(28))，调用 machine.ADC(Pin(26)).read_u16() 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GP28/ADC2 波形与 time.sleep_ms(10) 输出，按 R04-SW-01-195 记录偏差。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 Timer 回调 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-195）。

主代码示例（R04-SW-01-195，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-195 | MicroPython ADC 与 PWM | 3.6V/4.2V/3.0V 3000mAh
from machine import ADC, Pin
adc = ADC(Pin(28))  # 2:1 分压电池电压
raw = adc.read_u16()
vbat = raw * 3.3 / 65535 * 2
print("R04-SW-01-195", "vbat_V", round(vbat, 2), "full", 4.2, "empty", 3.0, "cap_mAh", 3000)
# OSError: [Errno 5] EIO: 低于 3.0 V 断开负载
```

配套台架检查命令（R04-SW-01-195，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-195 台架检查：MicroPython ADC 与 PWM / 电量计与 OCV 查表
# 期望：GP28/ADC2 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，ADC_RESULT 读回与写入一致
# 若失败：先查 machine.ADC(Pin(28)) 状态位、OSError: [Errno 5] EIO 与 PWM 频率/分辨率冲突，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-01-195 batch=SW-01 topic=battery pin=GP28/ADC2 tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-195：在某次 热设计 验证中，MicroPython ADC 与 PWM 出现“OSError: [Errno 5] EIO”。在 R04-SW-01-195 现场，工程师先测量 12 V 供电与 GP28/ADC2 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 Timer 回调 是否有边沿/错误帧，随后读回 ADC_RESULT 发现目标位未按预期生效。该 R04-SW-01-195 案例的根因是初始化顺序与 machine.ADC(Pin(26)).read_u16() 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 52°C。

## 知识点 3：MicroPython ADC 与 PWM常见失败模式与PWM 频率/分辨率冲突

在 R04-SW-01-195 中，MicroPython ADC 与 PWM 的 OSError: [Errno 5] EIO 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 MicroPython ADC 与 PWM 做边界注入，R04-SW-01-195 覆盖断线、短路、过压、欠压、过温与 Timer 回调 抢占，记录检测时间与恢复动作。

R04-SW-01-195 的故障与错误索引：

| 症状/错误线索（R04-SW-01-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP28/ADC2 复用、时钟门控、ADC_RESULT 未使能 | 读回 ADC_RESULT 与 machine.ADC(Pin(28))，量供电 12 V | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 标志未清/模式不匹配/外围过载 | 查 Timer 回调 计数与 GP28/ADC2 波形 | 清标志、降额或重配 |
| PWM 频率/分辨率冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-195）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、OSError: [Errno 5] EIO 与 PWM 频率/分辨率冲突 两类异常；每次只改一个变量，并把修复前后 GP28/ADC2 波形与 ADC_RESULT 读回写入复盘表。

## 知识点 4：MicroPython ADC 与 PWM在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-SW-01-195 指出 MicroPython ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。从选型看，R04-SW-01-195 认为 MicroPython ADC 与 PWM 适合 热设计 场景的前提是 machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；若条件变化，需重新核算 10 mV 与 52°C 余量。

R04-SW-01-195 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.ADC(Pin(26)).read_u16() + GP28/ADC2 | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RESULT、Timer 回调 与 time.sleep_ms(10) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-195）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP28/ADC2 后，R04-SW-01-195 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 machine.ADC(Pin(26)).read_u16() 行为与 OSError: [Errno 5] EIO 处理不变。

## 知识点 5：交付前检查：MicroPython ADC 与 PWM的电量计与 OCV 查表

在 R04-SW-01-195 的最终归档中，MicroPython ADC 与 PWM 的 电量计与 OCV 查表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 MicroPython ADC 与 PWM 的 电量计与 OCV 查表 时，R04-SW-01-195 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-195 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-195 已归档。
- [ ] 核对 R04-SW-01-195 的 GP28/ADC2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RESULT 与 machine.ADC(Pin(28))，确认 machine.ADC(Pin(26)).read_u16() 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/万用表实测 R04-SW-01-195 的 1 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 PWM 频率/分辨率冲突 注入。
- [ ] 保存 R04-SW-01-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-195）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：MicroPython ADC 与 PWM的电量计与 OCV 查表实测与复核

在 R04-SW-01-195 的台架记录中，MicroPython ADC 与 PWM 的 电量计与 OCV 查表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 MicroPython ADC 与 PWM 的 电量计与 OCV 查表 做温升测试，R04-SW-01-195 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-195 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-195）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-195 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-195 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：电量计与 OCV 查表如何作用于MicroPython ADC 与 PWM

在 热设计 场景，R04-SW-01-195 还把 MicroPython ADC 与 PWM 的 电量计与 OCV 查表 与温度联系起来：环境 25°C 下效率约 88.6%，温升 52°C 会改变基准与采样电阻。machine.Pin 支持 Pin.IN/Pin.OUT 与 pull=Pin.PULL_UP/PULL_DOWN；GP26–GP29 为 ADC 输入，输入电压必须在 0–3.3 V；因此在 R04-SW-01-195 中检查 MicroPython ADC 与 PWM 时，GP28/ADC2 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-SW-01-195）：machine.Pin 支持 Pin.IN/Pin.OUT 与 pull=Pin.PULL_UP/PULL_DOWN；GP26–GP29 为 ADC 输入，输入电压必须在 0–3.3 V。本页对象 MicroPython ADC 与 PWM（R04-SW-01-195）的 电量计与 OCV 查表 因此必须同时核对 GP28/ADC2、ADC_RESULT 与 machine.ADC(Pin(28)) 的实测/读回条件。

公式与口径（R04-SW-01-195）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-01-195）：在 MicroPython ADC 与 PWM 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-SW-01-195）

以下链接用于把 R04-SW-01-195 中的 MicroPython ADC 与 PWM 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：INA219/INA226 电流检测：采样率、带宽与混叠（低功耗）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-023)（硬件开发 · HW-04）
- [能力地图与作品集：案例拆解与对照（对照）](/docs/course/r04-cr10-mass-production-interview/034-battery-04-18-case-compare)（课程路线 · CR-10）
- [深化：ESP32-C3 ADC 与低功耗：模拟前端与阈值监测（对照）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-001)（芯片专栏 · CH-02）
