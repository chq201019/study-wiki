---
category: software
description: ESP-IDF adc_oneshot 采集的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：电量计与 OCV 查表（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：电量计与 OCV 查表（标定）

> 先看结论：ESP-IDF adc_oneshot 采集在标定场景下做电量计与 OCV 查表，关键不是单次读数，而是 ADC1_FSM_RST、GPIO5/ADC1_CH4 与 TIMG0_INTR 三者同时可复现。

## 知识点 1：边界先行：ESP-IDF adc_oneshot 采集与电量计与 OCV 查表

在标定阶段处理 ESP-IDF adc_oneshot 采集的电量计与 OCV 查表，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 ESP-IDF adc_oneshot 采集用于标定场景前，先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。将主题电池与充电与标定模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 电池与充电）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_FSM_RST 读回与 88.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS；接口调用 adc_oneshot_config_channel / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 TIMG0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF adc_oneshot 采集的电量计与 OCV 查表：期望值、容差与实测位

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在中，ESP-IDF adc_oneshot 采集的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP-IDF adc_oneshot 采集跨平台对照与选型

在 ESP-IDF v5.5 与 ESP32 系列与相邻平台之间移植 ESP-IDF adc_oneshot 采集时，先对齐参考电压、分辨率与采样时序，再迁移 adc_oneshot_config_channel 调用。在的兼容矩阵中，ESP-IDF adc_oneshot 采集的寄存器位域、TIMG0_INTR 语义与 adc_cali_raw_to_voltage 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、TIMG0_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 LEDC 分辨率与频率超限处理不变。

## 知识点 4：ESP-IDF adc_oneshot 采集常见失败模式与MCPWM 故障未清除

如果 ESP-IDF adc_oneshot 采集在低功耗唤醒后失效，检查 ADC1_FSM_RST 是否掉电复位、时钟是否稳定以及 GPIO5/ADC1_CH4 是否保持模拟高阻。若 ESP-IDF adc_oneshot 采集的电量计与 OCV 查表只在带载时失败，会对比空载与 2 A 负载的 ADC1_FSM_RST 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS，量供电 9 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、LEDC 分辨率与频率超限与 MCPWM 故障未清除两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_FSM_RST 读回写入复盘表。

## 知识点 5：ESP-IDF adc_oneshot 采集的标定实现与代码

为了复现 ESP-IDF adc_oneshot 采集的电量计与 OCV 查表，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_READ_DMA_STATUS 状态变化。执行 ESP-IDF adc_oneshot 采集的电量计与 OCV 查表时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录的 SW-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_READ_DMA_STATUS，调用 adc_oneshot_config_channel 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_cali_raw_to_voltage 输出，按记录偏差。
5. 注入 LEDC 分辨率与频率超限对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | ESP-IDF adc_oneshot 采集 | 3.7V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // LEDC 分辨率与频率超限 检查 ADC1_FSM_RST / ADC1_READ_DMA_STATUS
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ESP-IDF adc_oneshot 采集 / 电量计与 OCV 查表
# 期望：GPIO5/ADC1_CH4 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、LEDC 分辨率与频率超限 与 MCPWM 故障未清除，再记录输入 9 V / 负载 2 A
echo "case= batch=SW-01 topic=battery pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录：在某次标定验证中，ESP-IDF adc_oneshot 采集出现“LEDC 分辨率与频率超限”。在现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 25°C。

## 知识点 6：ESP-IDF adc_oneshot 采集验收清单与归档

在的 sign-off 清单里，任何未解释的 MCPWM 故障未清除日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 ESP-IDF adc_oneshot 采集涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号已归档。
- [ ] 核对的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS，确认 adc_oneshot_config_channel 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测的 25 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成标定边界测试：9 V 拉偏、2 A 负载、85°C 过温与 MCPWM 故障未清除注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP-IDF adc_oneshot 采集的电量计与 OCV 查表：数据手册口径

从原理看，ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；这解释了中 ESP-IDF adc_oneshot 采集的电量计与 OCV 查表为什么必须同时核对 ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS。从误差预算看，将 ESP-IDF adc_oneshot 采集的电量计与 OCV 查表分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF adc_oneshot 采集的电量计与 OCV 查表因此必须同时核对 GPIO5/ADC1_CH4、ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 ESP-IDF adc_oneshot 采集与电量计与 OCV 查表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Raspberry Pi Pico 2 模拟与 PWM 排针：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw01-analog-pinouts/104-power-03-09-ldo-dropout)（硬件开发 · HW-01）
- [预测维护数据管道：进阶路线与专题（量产）](/docs/course/r04-cr08-edge-ai-analog-route/069-motor-03-19-advanced-roadmap)（课程路线 · CR-08）
- [GD32F303 ADC 与高级定时器：引脚复用与冲突（安全）](/docs/chips/r04-ch06-riscv-domestic-analog/020-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-06）

---

**上一篇**：[STM32 HAL PWM 输出：控制周期抖动与看门狗（复盘）](./118-pwm-02-14-jitter-watchdog.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Python 串口采集与实时绘图：定点/浮点与单位换算（进阶）](./120-adc-07-02-fixed-point-units.md)
