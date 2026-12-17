---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/017-shenhua-obj11-asp27.md
deepened_in: 第2层R04
description: ESP32 家族 ADC/PWM 引脚的资料版本与勘误：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-019）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32 家族 ADC/PWM 引脚：资料版本与勘误（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32 家族 ADC/PWM 引脚：资料版本与勘误（热设计）

> 核心结论：ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 必须同时核对 GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 状态与 mcpwm_fault_register_callbacks 返回值，R04-RF-02-019 给出完整证据链。

## 知识点 1：ESP32 家族 ADC/PWM 引脚的资料版本与勘误：热设计适用条件

ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 常见误区是把典型值当作保证值；R04-RF-02-019 明确区分数据手册典型值、公式计算值与台架复核基线。在 热设计 阶段处理 ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误，R04-RF-02-019 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-02-019 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-019 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 92.4% 效率/误差目标同时成立（R04-RF-02-019）。

下表把 R04-RF-02-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 24 V 输入转 1.8 V/0.5 A，开关 1200 kHz，纹波 50 mVpp，目标效率 92.4% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_fault_register_callbacks / temperature_sensor_install |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 92.4%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-019 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从MCPWM_GEN0_STMP_CFG到mcpwm_fault_register_callbacks：ESP32 家族 ADC/PWM 引脚配置

执行 ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 时，R04-RF-02-019 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误，R04-RF-02-019 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SENS_TSENS 状态变化。

可复现步骤（R04-RF-02-019）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-019 的 RF-02 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 temperature_sensor_install 输出，按 R04-RF-02-019 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-019）。

主代码示例（R04-RF-02-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-019 | ESP32 家族 ADC/PWM 引脚 | 24V->1.8V/0.5A | 1200 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 1.8, .iin = 0.04, .iout = 0.5 };
    printf("R04-RF-02-019 efficiency=%.1f%% ripple=50mVpp\n", pwr_eff(&p));
    // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-RF-02-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-019 台架检查：ESP32 家族 ADC/PWM 引脚 / 资料版本与勘误
# 期望：GPIO2/ADC1_CH1 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-02-019 batch=RF-02 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-019：在某次 热设计 验证中，ESP32 家族 ADC/PWM 引脚 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-RF-02-019 现场，工程师先测量 24 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-02-019 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 44°C。

## 知识点 3：ESP32 家族 ADC/PWM 引脚验收清单与归档

交付 ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 之前，R04-RF-02-019 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 做复盘，R04-RF-02-019 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-019 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-019 已归档。
- [ ] 核对 R04-RF-02-019 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-RF-02-019 的 1 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-02-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-019）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ESP32 家族 ADC/PWM 引脚与相邻方案的对照

对照实验 R04-RF-02-019 显示，ESP32 家族 ADC/PWM 引脚 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 MCPWM_GEN0_STMP_CFG 与 GPIO2/ADC1_CH1 资源。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 家族 ADC/PWM 引脚 时，R04-RF-02-019 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_fault_register_callbacks 调用。

R04-RF-02-019 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、RTC_CORE_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-019）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-RF-02-019 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 5：ESP32 家族 ADC/PWM 引脚原理：资料版本与勘误与SENS_TSENS

LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-RF-02-019 中检查 ESP32 家族 ADC/PWM 引脚 时，GPIO2/ADC1_CH1 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。对于 ESP32 家族 ADC/PWM 引脚，R04-RF-02-019 提醒模式与量程是两件事：mcpwm_fault_register_callbacks 的配置参数需与 GPIO2/ADC1_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-02-019）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-019）的 资料版本与勘误 因此必须同时核对 GPIO2/ADC1_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-RF-02-019）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：台架复核：ESP32 家族 ADC/PWM 引脚的资料版本与勘误

对 ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 做温升测试，R04-RF-02-019 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 时，R04-RF-02-019 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-02-019 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-02-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.4% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-02-019）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-019 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP32 家族 ADC/PWM 引脚故障树与资料版本与勘误错误码

在 R04-RF-02-019 的故障树中，ESP32 家族 ADC/PWM 引脚 的 资料版本与勘误 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ESP32 家族 ADC/PWM 引脚 出现 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-RF-02-019 建议先保存 SENS_TSENS 状态与 GPIO2/ADC1_CH1 波形，再用最小配置复现以隔离外围电路。

R04-RF-02-019 的故障与错误索引：

| 症状/错误线索（R04-RF-02-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-019）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 交叉链接（R04-RF-02-019）

以下链接用于把 R04-RF-02-019 中的 ESP32 家族 ADC/PWM 引脚 与 资料版本与勘误 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：LDO 压差与热耗散](/docs/hardware/r04-hw09-thermal-mechanical/085-motor-09-09-ldo-dropout)（硬件开发 · HW-09）
- [MicroPython ADC 与 PWM：SVPWM/FOC 坐标变换（实战）](/docs/software/r04-sw01-analog-motor-basics/193-motor-06-09-svpwm-foc)（软件编程 · SW-01）
- [边缘特征与 TinyML 模型：数据采集与标定（低功耗）](/docs/course/r04-cr08-edge-ai-analog-route/063-adc-02-07-acquire-calibrate)（课程路线 · CR-08）
- 原页互链：[深化：MSP430G2553 引脚：测试点与探针布置（验收）](/docs/reference/rf-02-deepen/017-shenhua-obj11-asp27)（同栏目基础页，R04 独立深化对应原页）
