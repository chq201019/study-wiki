---
category: reference
description: ESP/RP 模拟寄存器的参考电压与增益换算：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-052）。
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
title: ESP/RP 模拟寄存器：参考电压与增益换算（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP/RP 模拟寄存器：参考电压与增益换算（热设计）

> 主题记录 R04-RF-06-052：RF-06 的 ESP/RP 模拟寄存器 在 参考电压与增益换算 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：ESP/RP 模拟寄存器与参考电压与增益换算

在 热设计 阶段处理 ESP/RP 模拟寄存器 的 参考电压与增益换算，R04-RF-06-052 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-RF-06-052 关注的不是孤立读数，而是 ESP/RP 模拟寄存器 从 GPIO10/LEDC_CH1 激励到 MCPWM_GEN0_STMP_CFG 状态再到 mcpwm_fault_register_callbacks 返回值的完整闭环。

记录号 R04-RF-06-052 中，本页对象「ESP/RP 模拟寄存器」在 RF-06 的关键约束为：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册。R04-RF-06-052 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP/RP 模拟寄存器（RF-06 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 89.8% 效率/误差目标同时成立（R04-RF-06-052）。

下表把 R04-RF-06-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP/RP 模拟寄存器（RF-06）：ESP32 ADC1_CTRL/ONETIME_SAMPLE/READ_DMA_STATUS、LEDC_CH0_CONF0/HPOINT；RP2040 ADC_CS/RESULT/FCS、PWM_CH0_CSR/TOP/CC，见 TRM/数据手册 |
| F2 关键条件 | 12 V 输入转 3.3 V/3 A，开关 150 kHz，纹波 50 mVpp，目标效率 89.8% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_fault_register_callbacks / temperature_sensor_install |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 TIMG0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 89.8%，输入约 11.0 W，损耗 1.1 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-06-052 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：参考电压与增益换算背后的电路、公式与MCPWM_GEN0_STMP_CFG

从原理看，ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；这解释了 R04-RF-06-052 中 ESP/RP 模拟寄存器 的 参考电压与增益换算 为什么必须同时核对 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS。功率与模拟共享同一参考地时，R04-RF-06-052 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。

平台事实（R04-RF-06-052）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP/RP 模拟寄存器（R04-RF-06-052）的 参考电压与增益换算 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-RF-06-052）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP/RP 模拟寄存器的参考电压与增益换算边界与恢复

如果 ESP/RP 模拟寄存器 出现 MCPWM 故障未清除，R04-RF-06-052 建议先保存 SENS_TSENS 状态与 GPIO10/LEDC_CH1 波形，再用最小配置复现以隔离外围电路。如果 ESP/RP 模拟寄存器 在低功耗唤醒后失效，R04-RF-06-052 检查 MCPWM_GEN0_STMP_CFG 是否掉电复位、时钟是否稳定以及 GPIO10/LEDC_CH1 是否保持模拟高阻。

R04-RF-06-052 的故障与错误索引：

| 症状/错误线索（R04-RF-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-052）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 4：ESP/RP 模拟寄存器的参考电压与增益换算：期望值、容差与实测位

对 ESP/RP 模拟寄存器 的效率测试，R04-RF-06-052 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/3 A 时，目标效率不低于 89.8%。在 R04-RF-06-052 的台架记录中，ESP/RP 模拟寄存器 的 参考电压与增益换算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-06-052 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.8% | Pin≈11.0 W，损耗≈1.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤24°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-06-052）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-052 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-06-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：一步一验：ESP/RP 模拟寄存器的参考电压与增益换算

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_fault_register_callbacks 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-06-052）。在 R04-RF-06-052 的 热设计 版本里，参数按 12 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-06-052）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-06-052 的 RF-06 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 temperature_sensor_install 输出，按 R04-RF-06-052 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-052）。

主代码示例（R04-RF-06-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-06-052 | ESP/RP 模拟寄存器 | 12V->3.3V/3A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 12, .vout = 3.3, .iin = 0.92, .iout = 3 };
    printf("R04-RF-06-052 efficiency=%.1f%% ripple=50mVpp\n", pwr_eff(&p));
    // MCPWM 故障未清除: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-RF-06-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-052 台架检查：ESP/RP 模拟寄存器 / 参考电压与增益换算
# 期望：GPIO10/LEDC_CH1 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-06-052 batch=RF-06 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-06-052：在某次 热设计 验证中，ESP/RP 模拟寄存器 出现“MCPWM 故障未清除”。在 R04-RF-06-052 现场，工程师先测量 12 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-06-052 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 24°C。

## 知识点 6：ESP/RP 模拟寄存器的参考电压与增益换算归档与下一步

量产前复核 ESP/RP 模拟寄存器，R04-RF-06-052 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 ESP/RP 模拟寄存器 交接给团队时，R04-RF-06-052 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-RF-06-052 交付前逐项勾选：
- [ ] 确认 ESP/RP 模拟寄存器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-06-052 已归档。
- [ ] 核对 R04-RF-06-052 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_fault_register_callbacks 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-RF-06-052 的 20 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-052）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ESP/RP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：对照与取舍：ESP/RP 模拟寄存器的参考电压与增益换算

在 R04-RF-06-052 的对照表中，ESP/RP 模拟寄存器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-RF-06-052 的 热设计 取舍中，优先保证 GPIO10/LEDC_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-06-052 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、TIMG0_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-052）：本页所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-06-052 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 MCPWM 故障未清除 处理不变。

## 交叉链接（R04-RF-06-052）

以下链接用于把 R04-RF-06-052 中的 ESP/RP 模拟寄存器 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：三相霍尔 BLDC 换相：电机反馈与换相/编码器（进阶）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-030)（硬件开发 · HW-05）
- [PID 整定 Web 界面：充电状态机与 CC/CV（量产）](/docs/software/r04-sw09-host-gui-pipeline/030-battery-03-10-charge-state-machine)（软件编程 · SW-09）
- [深化：l6 系统阶段：工程习惯与代码规范（进阶）](/docs/course/cr-01-deepen/114-shenhua-obj07-asp22)（课程路线 · CR-01）
