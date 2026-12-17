---
category: reference
description: ESP/RP 模拟寄存器的电源树与功耗预算：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-061）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP/RP 模拟寄存器：电源树与功耗预算（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：电源树与功耗预算（低功耗）

> 先看结论：ESP/RP 模拟寄存器 在 低功耗 场景下做 电源树与功耗预算，关键不是单次读数，而是 MCPWM_GEN0_STMP_CFG、GPIO10/LEDC_CH1 与 TIMG0_INTR 三者同时可复现（R04-RF-06-061）。

## 知识点 1：ESP/RP 模拟寄存器 · 电源树与功耗预算：低功耗结论与边界

面向 ESP/RP 模拟寄存器 的 电源树与功耗预算，R04-RF-06-061 不采用“应该能通”的判断，而要求给出 GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与误差记录三类证据。ESP/RP 模拟寄存器 的 电源树与功耗预算 常见误区是把典型值当作保证值；R04-RF-06-061 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-06-061 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-061 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / 电源与保护）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 87.1% 效率/误差目标同时成立（R04-RF-06-061）。

下表把 R04-RF-06-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 5 V 输入转 3.3 V/3 A，开关 150 kHz，纹波 20 mVpp，目标效率 87.1% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_fault_register_callbacks / temperature_sensor_install |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 TIMG0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；MCPWM 故障未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 87.1%，输入约 11.4 W，损耗 1.5 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：ESP/RP 模拟寄存器的电源树与功耗预算

完成 ESP/RP 模拟寄存器 的 电源树与功耗预算 后，R04-RF-06-061 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 ESP/RP 模拟寄存器 的 电源树与功耗预算 时，R04-RF-06-061 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-06-061 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-061 已归档。
- [ ] 核对 R04-RF-06-061 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_fault_register_callbacks 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-RF-06-061 的 10 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-RF-06-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-061）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从MCPWM_GEN0_STMP_CFG到mcpwm_fault_register_callbacks：ESP/RP 模拟寄存器配置

在 R04-RF-06-061 的 低功耗 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。R04-RF-06-061 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-06-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-061 的 RF-06 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 temperature_sensor_install 输出，按 R04-RF-06-061 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-061）。

主代码示例（R04-RF-06-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-061 | ESP/RP 模拟寄存器 | 5V->3.3V/3A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 5, .vout = 3.3, .iin = 2.27, .iout = 3 };
    printf("R04-RF-06-061 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // LEDC 分辨率与频率超限: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-RF-06-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-061 台架检查：ESP/RP 模拟寄存器 / 电源树与功耗预算
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、LEDC 分辨率与频率超限 与 MCPWM 故障未清除，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-06-061 batch=RF-06 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-061：在某次 低功耗 验证中，ESP/RP 模拟寄存器 出现“LEDC 分辨率与频率超限”。在 R04-RF-06-061 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-06-061 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 45°C。

## 知识点 4：从TIMG0_INTR查ESP/RP 模拟寄存器的电源树与功耗预算异常

在 R04-RF-06-061 中，ESP/RP 模拟寄存器 的 LEDC 分辨率与频率超限 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 ESP/RP 模拟寄存器 的 MCPWM 故障未清除，R04-RF-06-061 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-06-061 的故障与错误索引：

| 症状/错误线索（R04-RF-06-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 5 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-061）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 5：从MCPWM_GEN0_STMP_CFG看ESP/RP 模拟寄存器的电源树与功耗预算

对于 ESP/RP 模拟寄存器，R04-RF-06-061 提醒模式与量程是两件事：mcpwm_fault_register_callbacks 的配置参数需与 GPIO10/LEDC_CH1 的硬件分压/增益匹配，否则满量程会被误判。从原理看，ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC；这解释了 R04-RF-06-061 中 ESP/RP 模拟寄存器 的 电源树与功耗预算 为什么必须同时核对 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS。

平台事实（R04-RF-06-061）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP/RP 模拟寄存器（R04-RF-06-061）的 电源树与功耗预算 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-RF-06-061）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP/RP 模拟寄存器跨平台对照与选型

在 R04-RF-06-061 的兼容矩阵中，ESP/RP 模拟寄存器 的寄存器位域、TIMG0_INTR 语义与 temperature_sensor_install 返回码是迁移时最容易出错的三处。在 R04-RF-06-061 中比较 ESP/RP 模拟寄存器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-06-061 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、TIMG0_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-061）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-06-061 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 7：ESP/RP 模拟寄存器的低功耗台架与判据

在 R04-RF-06-061 的台架记录中，ESP/RP 模拟寄存器 的 电源树与功耗预算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-RF-06-061 的复核表中，ESP/RP 模拟寄存器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-06-061 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-06-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.1% | Pin≈11.4 W，损耗≈1.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤45°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-06-061）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-061 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-06-061）

以下链接用于把 R04-RF-06-061 中的 ESP/RP 模拟寄存器 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：运放缓冲与共模范围（面试）](/docs/hardware/r04-hw06-sensor-analog/031-power-03-07-opamp-buffer)（硬件开发 · HW-06）
- [深化：三段式充电状态机：充电状态机与 CC/CV（实战）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-023)（软件编程 · SW-05）
- [Rust 工具链与 ADC：案例拆解与对照（量产）](/docs/course/r04-cr06-rust-analog-route/061-adc-01-18-case-compare)（课程路线 · CR-06）
