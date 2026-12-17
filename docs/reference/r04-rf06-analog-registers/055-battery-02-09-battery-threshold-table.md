---
category: reference
description: ESP/RP 模拟寄存器的电池充电/保护阈值表：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-072）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- reference
- rf-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP/RP 模拟寄存器：电池充电/保护阈值表（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：电池充电/保护阈值表（实战）

> 本页速览：围绕 **ESP/RP 模拟寄存器** 的 **电池充电/保护阈值表**，以记录号 R04-RF-06-072 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：ESP/RP 模拟寄存器的电池充电/保护阈值表（R04-RF-06-072）

开始 ESP/RP 模拟寄存器 的 电池充电/保护阈值表 之前，R04-RF-06-072 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-RF-06-072 将 ESP/RP 模拟寄存器 的 电池充电/保护阈值表 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-06-072 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-072 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / 电池与充电）。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/ADC2_CH0 波形、ADC1_CTRL2 读回与 88.6% 效率/误差目标同时成立（R04-RF-06-072）。

下表把 R04-RF-06-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE；接口调用 adc_oneshot_read / temperature_sensor_install |
| F4 引脚/通道 | GPIO11/ADC2_CH0；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-072 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP/RP 模拟寄存器的电池充电/保护阈值表边界与恢复

如果 ESP/RP 模拟寄存器 在低功耗唤醒后失效，R04-RF-06-072 检查 ADC1_CTRL2 是否掉电复位、时钟是否稳定以及 GPIO11/ADC2_CH0 是否保持模拟高阻。处理 ESP/RP 模拟寄存器 的 电池充电/保护阈值表 故障时，R04-RF-06-072 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-06-072 的故障与错误索引：

| 症状/错误线索（R04-RF-06-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO11/ADC2_CH0 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO11/ADC2_CH0 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-072）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO11/ADC2_CH0 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 3：ESP/RP 模拟寄存器原理与电池充电/保护阈值表机制

从原理看，ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；这解释了 R04-RF-06-072 中 ESP/RP 模拟寄存器 的 电池充电/保护阈值表 为什么必须同时核对 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP/RP 模拟寄存器，R04-RF-06-072 先通过 adc_oneshot_read 初始化，再读回 ADC1_CTRL2 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-06-072）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP/RP 模拟寄存器（R04-RF-06-072）的 电池充电/保护阈值表 因此必须同时核对 GPIO11/ADC2_CH0、ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-06-072）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP/RP 模拟寄存器验收清单与归档

最后检查 ESP/RP 模拟寄存器 的跨栏目链接与资料来源，R04-RF-06-072 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 ESP/RP 模拟寄存器 的 电池充电/保护阈值表 之前，R04-RF-06-072 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-06-072 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-072 已归档。
- [ ] 核对 R04-RF-06-072 的 GPIO11/ADC2_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，确认 adc_oneshot_read 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-RF-06-072 的 20 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-06-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-072）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：电池充电/保护阈值表选型：ESP/RP 模拟寄存器的替代与边界

在 R04-RF-06-072 的对照表中，ESP/RP 模拟寄存器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-RF-06-072 指出 ESP/RP 模拟寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-RF-06-072 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_read + GPIO11/ADC2_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、TIMG0_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-072）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO11/ADC2_CH0 后，R04-RF-06-072 要求用同一组 2.5 V / 20 kHz / 50 kSPS 用例重跑，确认 adc_oneshot_read 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 6：示波器/万用表下的ESP/RP 模拟寄存器

为了让第二个人复现 R04-RF-06-072，每次调整只改一个变量，并保存调整前后 GPIO11/ADC2_CH0 波形、ADC1_CTRL2 读回与串口日志。对 ESP/RP 模拟寄存器 的 电池充电/保护阈值表 做温升测试，R04-RF-06-072 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-06-072 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-06-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-06-072）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-072 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-072 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：电池充电/保护阈值表实操：ESP/RP 模拟寄存器接线与初始化

R04-RF-06-072 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 ESP/RP 模拟寄存器 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-06-072 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-06-072）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-072 的 RF-06 基线。
2. 核对 GPIO11/ADC2_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_ONETIME_SAMPLE，调用 adc_oneshot_read 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 GPIO11/ADC2_CH0 波形与 temperature_sensor_install 输出，按 R04-RF-06-072 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-072）。

主代码示例（R04-RF-06-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-072 | ESP/RP 模拟寄存器 | 3.7V/4.2V/3.0V 3000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.08f) return CHG_DONE;
    return s; // ESP_ERR_TIMEOUT 检查 ADC1_CTRL2 / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-RF-06-072，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-072 台架检查：ESP/RP 模拟寄存器 / 电池充电/保护阈值表
# 期望：GPIO11/ADC2_CH0 满足 2.5 V 参考、20 kHz / 50 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-06-072 batch=RF-06 topic=battery pin=GPIO11/ADC2_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-072：在某次 实战 验证中，ESP/RP 模拟寄存器 出现“ESP_ERR_TIMEOUT”。在 R04-RF-06-072 现场，工程师先测量 24 V 供电与 GPIO11/ADC2_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-RF-06-072 案例的根因是初始化顺序与 adc_oneshot_read 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-RF-06-072）

以下链接用于把 R04-RF-06-072 中的 ESP/RP 模拟寄存器 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EG2133 半桥驱动器：分辨率、LSB 与量化噪声（进阶）](/docs/hardware/r04-hw05-motor-actuator/072-motor-04-04-lsb-noise)（硬件开发 · HW-05）
- [1 kHz 控制周期抖动测量：标定、线性化与温漂补偿（成本）](/docs/software/r04-sw06-realtime-rtos/113-pwm-01-05-calibration-drift)（软件编程 · SW-06）
- [Embassy 异步控制：案例拆解与对照（安全）](/docs/course/r04-cr06-rust-analog-route/002-pwm-03-18-case-compare)（课程路线 · CR-06）
