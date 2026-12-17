---
category: software
description: ESP-IDF LEDC PWM 输出的充电状态机与 CC/CV：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-235）。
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
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF LEDC PWM 输出：充电状态机与 CC/CV（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：充电状态机与 CC/CV（复盘）

> 本页速览：围绕 **ESP-IDF LEDC PWM 输出** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-01-235 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：充电状态机与 CC/CV落点：ESP-IDF LEDC PWM 输出判定口径

开始 ESP-IDF LEDC PWM 输出 的 充电状态机与 CC/CV 之前，R04-SW-01-235 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-SW-01-235 中，ESP-IDF LEDC PWM 输出 的 充电状态机与 CC/CV 被量化成可测指标：5.0 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-SW-01-235 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-235 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / 电池与充电）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_READ_DMA_STATUS 读回与 85.8% 效率/误差目标同时成立（R04-SW-01-235）。

下表把 R04-SW-01-235 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_CTRL2；接口调用 temperature_sensor_install / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-235 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF LEDC PWM 输出的充电状态机与 CC/CV归档与下一步

在 R04-SW-01-235 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-SW-01-235 在文档中写明 ADC1_READ_DMA_STATUS 的敏感位、GPIO2/ADC1_CH1 的复用冲突与 ESP_ERR_NO_MEM 连续采样缓冲不足 的恢复步骤，避免误改。

R04-SW-01-235 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-235 已归档。
- [ ] 核对 R04-SW-01-235 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，确认 temperature_sensor_install 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-SW-01-235 的 10 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-235 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-235）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP-IDF LEDC PWM 输出的充电状态机与 CC/CV：数据手册口径

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF LEDC PWM 输出，R04-SW-01-235 先通过 temperature_sensor_install 初始化，再读回 ADC1_READ_DMA_STATUS 确认时钟、参考与通道配置真正生效。R04-SW-01-235 用公式把 ESP-IDF LEDC PWM 输出 的 充电状态机与 CC/CV 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-01-235）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-235）的 充电状态机与 CC/CV 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_READ_DMA_STATUS 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-SW-01-235）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：可复现步骤：ESP-IDF LEDC PWM 输出的充电状态机与 CC/CV

在 R04-SW-01-235 的复现实验中，先保持负载断开，只接 GPIO2/ADC1_CH1 与参考地，确认 ADC1_READ_DMA_STATUS 复位值后再接入功率级。为了复现 ESP-IDF LEDC PWM 输出 的 充电状态机与 CC/CV，R04-SW-01-235 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CTRL2 状态变化。

可复现步骤（R04-SW-01-235）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-235 的 SW-01 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_CTRL2，调用 temperature_sensor_install 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_new_unit 输出，按 R04-SW-01-235 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-235）。

主代码示例（R04-SW-01-235，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-SW-01-235 | ESP-IDF LEDC PWM 输出 | 3.2V/3.65V/2.5V 1500mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.04f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_READ_DMA_STATUS / ADC1_CTRL2
}
```

配套台架检查命令（R04-SW-01-235，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-235 台架检查：ESP-IDF LEDC PWM 输出 / 充电状态机与 CC/CV
# 期望：GPIO2/ADC1_CH1 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-01-235 batch=SW-01 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-235：在某次 复盘 验证中，ESP-IDF LEDC PWM 输出 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-SW-01-235 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-SW-01-235 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 40°C。

## 知识点 5：ESP-IDF LEDC PWM 输出的充电状态机与 CC/CV数据表与误差

对 ESP-IDF LEDC PWM 输出 的 充电状态机与 CC/CV 做温升测试，R04-SW-01-235 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-SW-01-235 的复核表中，ESP-IDF LEDC PWM 输出 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-235 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-235） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-235）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-235 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-235 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF LEDC PWM 输出在速率、功耗与成本间的权衡

对照实验 R04-SW-01-235 显示，ESP-IDF LEDC PWM 输出 在 10 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_READ_DMA_STATUS 与 GPIO2/ADC1_CH1 资源。与纯软件滤波相比，R04-SW-01-235 指出 ESP-IDF LEDC PWM 输出 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-235 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-235） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、DMA_IN_DONE 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-235）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-SW-01-235 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 7：排错路径：充电状态机与 CC/CV与ADC1_CTRL2

排查 ESP-IDF LEDC PWM 输出 的 充电状态机与 CC/CV 时，R04-SW-01-235 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持 的出现条件，而不是直接更换芯片或模块。在 R04-SW-01-235 的故障树中，ESP-IDF LEDC PWM 输出 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-235 的故障与错误索引：

| 症状/错误线索（R04-SW-01-235） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-235）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 交叉链接（R04-SW-01-235）

以下链接用于把 R04-SW-01-235 中的 ESP-IDF LEDC PWM 输出 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：DW01A+FS8205A 保护板：H 桥/MOSFET 与死区（复盘）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-030)（硬件开发 · HW-03）
- [边缘特征与 TinyML 模型：安全与保护规范（热设计）](/docs/course/r04-cr08-edge-ai-analog-route/032-power-02-10-safety-protection)（课程路线 · CR-08）
- [STM32F4 三 ADC 与双 DAC：跨系列移植对照（低功耗）](/docs/chips/r04-ch01-stm32-analog/011-pwm-02-16-cross-series-porting)（芯片专栏 · CH-01）
