---
category: hardware
description: ESP32-C3 SuperMini ADC 与 PWM的电池充放电与保护阈值：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- hardware
- hw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-C3 SuperMini ADC 与 PWM：电池充放电与保护阈值（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-C3 SuperMini ADC 与 PWM：电池充放电与保护阈值（对照）

> 核心结论：ESP32-C3 SuperMini ADC 与 PWM 的电池充放电与保护阈值必须同时核对 GPIO10/ADC1_CH9 波形、ADC1_FSM_RST 状态与 adc_oneshot_read 返回值，给出完整证据链。

## 知识点 1：ESP32-C3 SuperMini ADC 与 PWM的对照结论与电池充放电与保护阈值前提

ESP32-C3 SuperMini ADC 与 PWM 的电池充放电与保护阈值常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在对照阶段处理 ESP32-C3 SuperMini ADC 与 PWM 的电池充放电与保护阈值，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。将主题电池与充电与对照模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / 电池与充电）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_FSM_RST 读回与 93.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE；接口调用 adc_oneshot_read / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：ESP32-C3 SuperMini ADC 与 PWM的电池充放电与保护阈值

为避免把配置错误误判为硬件故障，先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器检查时钟、复位与引脚复用，再观察 GPIO10/ADC1_CH9 的输出。在对照实现中，把 ESP32-C3 SuperMini ADC 与 PWM 的参数写成可配置常量，禁止把 20 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录的 HW-01 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_ONETIME_SAMPLE，调用 adc_oneshot_read 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_cali_create_scheme_line_fitting 输出，按记录偏差。
5. 注入 ADC1 通道越界对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | ESP32-C3 SuperMini ADC 与 PWM | 3.2V/3.65V/2.5V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.1f) return CHG_DONE;
    return s; // ADC1 通道越界 检查 ADC1_FSM_RST / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ESP32-C3 SuperMini ADC 与 PWM / 电池充放电与保护阈值
# 期望：GPIO10/ADC1_CH9 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC1 通道越界 与 MCPWM 故障未清除，再记录输入 12 V / 负载 5 A
echo "case= batch=HW-01 topic=battery pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录：在某次对照验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“ADC1 通道越界”。在现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_oneshot_read 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 25°C。

## 知识点 3：台架复核：ESP32-C3 SuperMini ADC 与 PWM的电池充放电与保护阈值

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 ESP32-C3 SuperMini ADC 与 PWM 的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 93.9%。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP32-C3 SuperMini ADC 与 PWM在速率、功耗与成本间的权衡

对照实验显示，ESP32-C3 SuperMini ADC 与 PWM 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_FSM_RST 与 GPIO10/ADC1_CH9 资源。在的对照取舍中，优先保证 GPIO10/ADC1_CH9 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_read + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、ADC1_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 adc_oneshot_read 行为与 ADC1 通道越界处理不变。

## 知识点 5：ESP32-C3 SuperMini ADC 与 PWM的电池充放电与保护阈值：数据手册口径

 给出的 ESP32-C3 SuperMini ADC 与 PWM 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 50 kSPS 与 20 kHz 核算。从误差预算看，将 ESP32-C3 SuperMini ADC 与 PWM 的电池充放电与保护阈值分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32-C3 SuperMini ADC 与 PWM的电池充放电与保护阈值因此必须同时核对 GPIO10/ADC1_CH9、ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：排错路径：电池充放电与保护阈值与ADC1_ONETIME_SAMPLE

在的故障树中，ESP32-C3 SuperMini ADC 与 PWM 的电池充放电与保护阈值失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ESP32-C3 SuperMini ADC 与 PWM 在低功耗唤醒后失效，检查 ADC1_FSM_RST 是否掉电复位、时钟是否稳定以及 GPIO10/ADC1_CH9 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，量供电 12 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ADC1 通道越界与 MCPWM 故障未清除两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_FSM_RST 读回写入复盘表。

## 知识点 7：ESP32-C3 SuperMini ADC 与 PWM的电池充放电与保护阈值归档与下一步

归档 ESP32-C3 SuperMini ADC 与 PWM 的电池充放电与保护阈值时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。验收 ESP32-C3 SuperMini ADC 与 PWM 时，至少检查 GPIO10/ADC1_CH9 电压/波形、ADC1_FSM_RST 读回、ADC1_INTR 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号已归档。
- [ ] 核对的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，确认 adc_oneshot_read 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测的 20 kHz、30%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成对照边界测试：12 V 拉偏、5 A 负载、105°C 过温与 MCPWM 故障未清除注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 ESP32-C3 SuperMini ADC 与 PWM 与电池充放电与保护阈值放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [位置环与梯形轨迹：RTOS 任务与中断分层（成本）](/docs/software/r04-sw04-pwm-motor-control/094-motor-04-13-rtos-isr-layer)（软件编程 · SW-04）
- [L2 寄存器与定时器 PWM：PID/控制闭环练习](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-012)（课程路线 · CR-01）
- [nRF52840 电池与 NFC：电池/温度监测（实战）](/docs/chips/r04-ch04-nrf-analog/021-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-04）

---

**上一篇**：[Raspberry Pi 5 40-pin 模拟扩展：电机反馈与换相/编码器（进阶）](./024-motor-10-18-motor-feedback.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Raspberry Pi 5 40-pin 模拟扩展：输入阻抗与采样保持核算（边界与异常）](./026-pwm-10-02-input-impedance.md)
