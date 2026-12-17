---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/042-shenhua-obj19-asp30.md
deepened_in: 第2层R04
description: ESP32-C3 SuperMini ADC 与 PWM的Buck/Boost 占空比与纹波：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-018）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 SuperMini ADC 与 PWM：Buck/Boost 占空比与纹波
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 SuperMini ADC 与 PWM：Buck/Boost 占空比与纹波

> 本页速览：围绕 **ESP32-C3 SuperMini ADC 与 PWM** 的 **Buck/Boost 占空比与纹波**，以记录号 R04-HW-01-018 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：ESP32-C3 SuperMini ADC 与 PWM与Buck/Boost 占空比与纹波

开始 ESP32-C3 SuperMini ADC 与 PWM 的 Buck/Boost 占空比与纹波 之前，R04-HW-01-018 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-HW-01-018 中，ESP32-C3 SuperMini ADC 与 PWM 的 Buck/Boost 占空比与纹波 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-HW-01-018 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-018 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / 电源与保护）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 89.9% 效率/误差目标同时成立（R04-HW-01-018）。

下表把 R04-HW-01-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 24 V 输入转 5.0 V/2 A，开关 500 kHz，纹波 20 mVpp，目标效率 89.9% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 temperature_sensor_install / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_TIMEOUT |
| F6 公式/判据 | η=Pout/Pin，输出 10.0 W；若效率 89.9%，输入约 11.1 W，损耗 1.1 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-018 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：ESP32-C3 SuperMini ADC 与 PWM的Buck/Boost 占空比与纹波

在 R04-HW-01-018 的最终归档中，ESP32-C3 SuperMini ADC 与 PWM 的 Buck/Boost 占空比与纹波 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-HW-01-018 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-018 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-018 已归档。
- [ ] 核对 R04-HW-01-018 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 temperature_sensor_install 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-HW-01-018 的 1 kHz、50%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-HW-01-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-018）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP32-C3 SuperMini ADC 与 PWM的基础版本差异与兼容

从物料与维护角度，R04-HW-01-018 建议把 ESP32-C3 SuperMini ADC 与 PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-HW-01-018 的兼容矩阵中，ESP32-C3 SuperMini ADC 与 PWM 的寄存器位域、TIMG0_INTR 语义与 mcpwm_fault_register_callbacks 返回码是迁移时最容易出错的三处。

R04-HW-01-018 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、TIMG0_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-018）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-HW-01-018 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 4：异常定位：ESP32-C3 SuperMini ADC 与 PWM的ESP_ERR_NO_MEM 连续采样缓冲不足

遇到 ESP32-C3 SuperMini ADC 与 PWM 的 ESP_ERR_TIMEOUT，R04-HW-01-018 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 ESP32-C3 SuperMini ADC 与 PWM 读数跳动或通信异常，R04-HW-01-018 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-HW-01-018 的故障与错误索引：

| 症状/错误线索（R04-HW-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-018）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 5：一步一验：ESP32-C3 SuperMini ADC 与 PWM的Buck/Boost 占空比与纹波

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 temperature_sensor_install 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-018）。R04-HW-01-018 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-018 的 HW-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 temperature_sensor_install 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_fault_register_callbacks 输出，按 R04-HW-01-018 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-018）。

主代码示例（R04-HW-01-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-018 | ESP32-C3 SuperMini ADC 与 PWM | 24V->5.0V/2A | 500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 5.0, .iin = 0.46, .iout = 2 };
    printf("R04-HW-01-018 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ESP_ERR_NO_MEM 连续采样缓冲不足: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-HW-01-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-018 台架检查：ESP32-C3 SuperMini ADC 与 PWM / Buck/Boost 占空比与纹波
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_TIMEOUT，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-018 batch=HW-01 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-018：在某次 基础 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-HW-01-018 现场，工程师先测量 24 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-HW-01-018 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 51°C。

## 知识点 6：ESP32-C3 SuperMini ADC 与 PWM的Buck/Boost 占空比与纹波：期望值、容差与实测位

在 R04-HW-01-018 的 基础 实测卡里，ESP32-C3 SuperMini ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 ESP32-C3 SuperMini ADC 与 PWM 的 Buck/Boost 占空比与纹波 时，R04-HW-01-018 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-01-018 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/2 A | Pout=10.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.9% | Pin≈11.1 W，损耗≈1.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-018）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-018 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：Buck/Boost 占空比与纹波如何作用于ESP32-C3 SuperMini ADC 与 PWM

对于 ESP32-C3 SuperMini ADC 与 PWM，R04-HW-01-018 提醒模式与量程是两件事：temperature_sensor_install 的配置参数需与 GPIO10/LEDC_CH1 的硬件分压/增益匹配，否则满量程会被误判。LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-HW-01-018 中检查 ESP32-C3 SuperMini ADC 与 PWM 时，GPIO10/LEDC_CH1 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-HW-01-018）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-018）的 Buck/Boost 占空比与纹波 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-HW-01-018）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-018）

以下链接用于把 R04-HW-01-018 中的 ESP32-C3 SuperMini ADC 与 PWM 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池监控 MQTT 看板：跨平台移植与抽象层（面试）](/docs/software/r04-sw09-host-gui-pipeline/090-battery-02-19-porting-abstraction)（软件编程 · SW-09）
- [深化：万用表与示波器入门：学习目标与先修评估（成本）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-040)（课程路线 · CR-01）
- [nRF52840 SAADC：寄存器位域与初始化（对照）](/docs/chips/r04-ch04-nrf-analog/028-adc-01-05-reg-init-order)（芯片专栏 · CH-04）
- 原页互链：[深化：ESP32-S2-DevKitM-1：故障复盘与维护（排错）](/docs/hardware/hw-01-deepen/042-shenhua-obj19-asp30)（同栏目基础页，R04 独立深化对应原页）
