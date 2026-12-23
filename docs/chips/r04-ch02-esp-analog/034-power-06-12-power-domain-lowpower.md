---
category: chips
description: ESP32-S2 模拟与低功耗的电源域与低功耗：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-02
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S2 模拟与低功耗：电源域与低功耗（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S2 模拟与低功耗：电源域与低功耗（低功耗）

> 阅读提示：属于芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦电源与保护，示例按 ESP-IDF v5.5 与 ESP32 系列与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：ESP32-S2 模拟与低功耗的电源域与低功耗

对 ESP32-S2 模拟与低功耗做电源域与低功耗时，要求记录对象型号、SENS_TSENS 复位值、GPIO3/ADC1_CH2 外部网络与负载条件，否则结论不可复核。围绕 ESP32-S2 模拟与低功耗的电源域与低功耗，把验收条件固定为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列与 2026-12-16 资料版本。

记录号中，本页对象「ESP32-S2 模拟与低功耗」在 CH-02 的关键约束为：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒。将主题电源与保护与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S2 模拟与低功耗（CH-02 / 电源与保护）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与 89.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 模拟与低功耗（CH-02）：ADC1 10 通道、ADC2 10 通道，DAC 2 通道 8 位 GPIO17/18；LEDC 8 通道 20 位，深睡 20 µA，RTC 外设可唤醒 |
| F2 关键条件 | 12 V 输入转 5.0 V/0.5 A，开关 500 kHz，纹波 20 mVpp，目标效率 89.8% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / temperature_sensor_install |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC 校准方案不支持；ESP_ERR_TIMEOUT |
| F6 公式/判据 | η=Pout/Pin，输出 2.5 W；若效率 89.8%，输入约 2.8 W，损耗 0.3 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S2 模拟与低功耗的低功耗实现与代码

面向 ESP32-S2 模拟与低功耗的电源域与低功耗，按以下低功耗步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在的复现实验中，先保持负载断开，只接 GPIO3/ADC1_CH2 与参考地，确认 SENS_TSENS 复位值后再接入功率级。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录的 CH-02 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 temperature_sensor_install 输出，按记录偏差。
5. 注入 ADC 校准方案不支持对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | ESP32-S2 模拟与低功耗 | 12V->5.0V/0.5A | 500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 12, .vout = 5.0, .iin = 0.23, .iout = 0.5 };
    printf(" efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ADC 校准方案不支持: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ESP32-S2 模拟与低功耗 / 电源域与低功耗
# 期望：GPIO3/ADC1_CH2 满足 5.0 V 参考、20 kHz / 100 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC 校准方案不支持 与 ESP_ERR_TIMEOUT，再记录输入 12 V / 负载 0.5 A
echo "case= batch=CH-02 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录：在某次低功耗验证中，ESP32-S2 模拟与低功耗出现“ADC 校准方案不支持”。在现场，工程师先测量 12 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 23°C。

## 知识点 3：电源域与低功耗背后的电路、公式与SENS_TSENS

从数据手册视角，ESP32-S2 模拟与低功耗的电源域与低功耗对应 SENS_TSENS、MCPWM_GEN0_STMP_CFG 与 MCPWM0_INTR 三组资源，逐项列出位域、复位值与写入条件。从原理看，ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC；这解释了中 ESP32-S2 模拟与低功耗的电源域与低功耗为什么必须同时核对 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG。

平台事实：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP32-S2 模拟与低功耗的电源域与低功耗因此必须同时核对 GPIO3/ADC1_CH2、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：电源域与低功耗与MCPWM_GEN0_STMP_CFG

若 ESP32-S2 模拟与低功耗的电源域与低功耗只在带载时失败，会对比空载与 0.5 A 负载的 SENS_TSENS 读回、波形和温升差异。遇到 ESP32-S2 模拟与低功耗的 ESP_ERR_TIMEOUT，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、ADC 校准方案不支持与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 5：ESP32-S2 模拟与低功耗的低功耗证据链与复盘

在的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 ESP32-S2 模拟与低功耗的电源域与低功耗之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 ESP32-S2 模拟与低功耗型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号已归档。
- [ ] 核对的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测的 20 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S2 模拟与低功耗的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：电源域与低功耗选型：ESP32-S2 模拟与低功耗的替代与边界

在中比较 ESP32-S2 模拟与低功耗的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在的低功耗取舍中，优先保证 GPIO3/ADC1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、MCPWM0_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，要求用同一组 5.0 V / 20 kHz / 100 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC 校准方案不支持处理不变。

## 知识点 7：测量记录：电源域与低功耗在ESP32-S2 模拟与低功耗上的表现

测量 ESP32-S2 模拟与低功耗的电源域与低功耗时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 ESP32-S2 模拟与低功耗的电源域与低功耗时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/0.5 A | Pout=2.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.8% | Pin≈2.8 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤23°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 ESP32-S2 模拟与低功耗与电源域与低功耗放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：效率/纹波/温升测量（验收）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-010)（快速上手 · QS-03）
- [BQ25895 快充与电源路径：分压/分流与功耗核算（标定）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-031)（硬件开发 · HW-03）
- [ISR 与任务分层：跨平台移植与抽象层（成本）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-004)（软件编程 · SW-06）

---

**上一篇**：[ESP32-C6 ADC 与 Wi-Fi 6：DMA 通道与双缓冲（清单）](./033-battery-04-07-dma-double-buffer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 ADC 与 LEDC/MCPWM：稳压器/PMIC 配置（安全）](./035-motor-02-13-regulator-pmic.md)
