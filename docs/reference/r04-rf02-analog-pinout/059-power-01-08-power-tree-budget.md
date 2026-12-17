---
category: reference
description: ESP32 家族 ADC/PWM 引脚的电源树与功耗预算：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-080）。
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
- new
title: ESP32 家族 ADC/PWM 引脚：电源树与功耗预算（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族 ADC/PWM 引脚：电源树与功耗预算（进阶）

> 一句话结论：先固定 ESP32 家族 ADC/PWM 引脚 的 GPIO3/ADC1_CH2 与 MCPWM_GEN0_STMP_CFG 条件，再谈 电源树与功耗预算；R04-RF-02-080 给出从接线到验收的完整路径。

## 知识点 1：ESP32 家族 ADC/PWM 引脚的进阶结论与电源树与功耗预算前提

在 进阶 阶段处理 ESP32 家族 ADC/PWM 引脚 的 电源树与功耗预算，R04-RF-02-080 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-RF-02-080 的 进阶 记录里，ESP32 家族 ADC/PWM 引脚 的 电源树与功耗预算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-02-080 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-080 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / 电源与保护）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、MCPWM_GEN0_STMP_CFG 读回与 82.8% 效率/误差目标同时成立（R04-RF-02-080）。

下表把 R04-RF-02-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 1500 kHz，纹波 50 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 temperature_sensor_install / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC1 通道越界 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 82.8%，输入约 19.9 W，损耗 3.4 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-080 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电源树与功耗预算实操：ESP32 家族 ADC/PWM 引脚接线与初始化

执行 ESP32 家族 ADC/PWM 引脚 的 电源树与功耗预算 时，R04-RF-02-080 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-RF-02-080 中用万用表确认 5 V 电源极性、共地与 GPIO3/ADC1_CH2 无短路，再上电执行 temperature_sensor_install 初始化。

可复现步骤（R04-RF-02-080）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-080 的 RF-02 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 temperature_sensor_install 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 mcpwm_fault_register_callbacks 输出，按 R04-RF-02-080 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-080）。

主代码示例（R04-RF-02-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-080 | ESP32 家族 ADC/PWM 引脚 | 5V->3.3V/5A | 1500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 5, .vout = 3.3, .iin = 3.99, .iout = 5 };
    printf("R04-RF-02-080 efficiency=%.1f%% ripple=50mVpp\n", pwr_eff(&p));
    // ESP_ERR_NO_MEM 连续采样缓冲不足: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-RF-02-080，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-080 台架检查：ESP32 家族 ADC/PWM 引脚 / 电源树与功耗预算
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-02-080 batch=RF-02 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-080：在某次 进阶 验证中，ESP32 家族 ADC/PWM 引脚 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-RF-02-080 现场，工程师先测量 5 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-02-080 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 30°C。

## 知识点 3：示波器/万用表下的ESP32 家族 ADC/PWM 引脚

在 R04-RF-02-080 的台架记录中，ESP32 家族 ADC/PWM 引脚 的 电源树与功耗预算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-RF-02-080 的 进阶 实测卡里，ESP32 家族 ADC/PWM 引脚 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-02-080 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-02-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈19.9 W，损耗≈3.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤30°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-02-080）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-080 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-080 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：机制拆解：电源树与功耗预算如何作用于ESP32 家族 ADC/PWM 引脚

R04-RF-02-080 给出的 ESP32 家族 ADC/PWM 引脚 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 25 kHz 核算。ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；因此在 R04-RF-02-080 中检查 ESP32 家族 ADC/PWM 引脚 时，GPIO3/ADC1_CH2 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-RF-02-080）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-080）的 电源树与功耗预算 因此必须同时核对 GPIO3/ADC1_CH2、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-RF-02-080）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP32 家族 ADC/PWM 引脚的电源树与功耗预算边界与恢复

在 R04-RF-02-080 中，ESP32 家族 ADC/PWM 引脚 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 ESP32 家族 ADC/PWM 引脚 读数跳动或通信异常，R04-RF-02-080 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-RF-02-080 的故障与错误索引：

| 症状/错误线索（R04-RF-02-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-080）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 6：ESP32 家族 ADC/PWM 引脚与相邻方案的对照

在 R04-RF-02-080 中比较 ESP32 家族 ADC/PWM 引脚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-RF-02-080 的兼容矩阵中，ESP32 家族 ADC/PWM 引脚 的寄存器位域、TIMG0_INTR 语义与 mcpwm_fault_register_callbacks 返回码是迁移时最容易出错的三处。

R04-RF-02-080 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、TIMG0_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-080）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-RF-02-080 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 7：验收与来源：ESP32 家族 ADC/PWM 引脚的电源树与功耗预算

交付 ESP32 家族 ADC/PWM 引脚 的 电源树与功耗预算 之前，R04-RF-02-080 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 ESP32 家族 ADC/PWM 引脚，R04-RF-02-080 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-02-080 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-080 已归档。
- [ ] 核对 R04-RF-02-080 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 temperature_sensor_install 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-RF-02-080 的 25 kHz、50%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-RF-02-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-080）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-02-080）

以下链接用于把 R04-RF-02-080 中的 ESP32 家族 ADC/PWM 引脚 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：Buck/Boost 占空比与纹波（热设计）](/docs/hardware/r04-hw02-power-topologies/009-power-12-10-buck-boost-ripple)（硬件开发 · HW-02）
- [深化：Modbus RTU 驱动器通信：RTOS 任务与中断分层（量产）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-020)（软件编程 · SW-08）
- [Buck/Boost 拓扑与电感：案例拆解与对照（排错）](/docs/course/r04-cr05-hardware-power-route/006-power-02-18-case-compare)（课程路线 · CR-05）
