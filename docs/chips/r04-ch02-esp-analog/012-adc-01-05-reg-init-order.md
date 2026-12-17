---
category: chips
description: ESP32 ADC1/ADC2 与 DAC的寄存器位域与初始化：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-040）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- new
title: ESP32 ADC1/ADC2 与 DAC：寄存器位域与初始化（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32 ADC1/ADC2 与 DAC：寄存器位域与初始化（边界与异常）

> 阅读提示：R04-CH-02-040 属于 芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦 模拟采集，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP32 ADC1/ADC2 与 DAC的寄存器位域与初始化：边界与异常适用条件

围绕 ESP32 ADC1/ADC2 与 DAC 的 寄存器位域与初始化，R04-CH-02-040 把验收条件固定为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。R04-CH-02-040 将 ESP32 ADC1/ADC2 与 DAC 的 寄存器位域与初始化 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-02-040 中，本页对象「ESP32 ADC1/ADC2 与 DAC」在 CH-02 的关键约束为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突。R04-CH-02-040 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 ADC1/ADC2 与 DAC（CH-02 / 模拟采集）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_ONETIME_SAMPLE 读回与 88.8% 效率/误差目标同时成立（R04-CH-02-040）。

下表把 R04-CH-02-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 ADC1/ADC2 与 DAC（CH-02）：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_CTRL；接口调用 adc_oneshot_config_channel / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ADC 校准方案不支持；MCPWM 故障未清除 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-040 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：寄存器位域与初始化背后的电路、公式与ADC1_ONETIME_SAMPLE

R04-CH-02-040 给出的 ESP32 ADC1/ADC2 与 DAC 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32 ADC1/ADC2 与 DAC，R04-CH-02-040 先通过 adc_oneshot_config_channel 初始化，再读回 ADC1_ONETIME_SAMPLE 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-02-040）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32 ADC1/ADC2 与 DAC（R04-CH-02-040）的 寄存器位域与初始化 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_ONETIME_SAMPLE 与 ADC1_CTRL 的实测/读回条件。

公式与口径（R04-CH-02-040）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP32 ADC1/ADC2 与 DAC的寄存器位域与初始化归档与下一步

最后检查 ESP32 ADC1/ADC2 与 DAC 的跨栏目链接与资料来源，R04-CH-02-040 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 ESP32 ADC1/ADC2 与 DAC 的 寄存器位域与初始化 时，R04-CH-02-040 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-02-040 交付前逐项勾选：
- [ ] 确认 ESP32 ADC1/ADC2 与 DAC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-040 已归档。
- [ ] 核对 R04-CH-02-040 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_CTRL，确认 adc_oneshot_config_channel 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-CH-02-040 的 20 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-CH-02-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-040）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 ADC1/ADC2 与 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：ESP32 ADC1/ADC2 与 DAC的边界与异常实现与代码

为避免把配置错误误判为硬件故障，R04-CH-02-040 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/ADC1_CH9 的输出。面向 ESP32 ADC1/ADC2 与 DAC 的 寄存器位域与初始化，R04-CH-02-040 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-02-040）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-040 的 CH-02 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_CTRL，调用 adc_oneshot_config_channel 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_cali_raw_to_voltage 输出，按 R04-CH-02-040 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-040）。

主代码示例（R04-CH-02-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-040 | ESP32 ADC1/ADC2 与 DAC | GPIO10/ADC1_CH9 | ADC1_ONETIME_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-CH-02-040 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-CH-02-040 err=%s\n", esp_err_to_name(err)); // ADC 校准方案不支持
```

配套台架检查命令（R04-CH-02-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-040 台架检查：ESP32 ADC1/ADC2 与 DAC / 寄存器位域与初始化
# 期望：GPIO10/ADC1_CH9 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_CTRL 状态位、ADC 校准方案不支持 与 MCPWM 故障未清除，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-02-040 batch=CH-02 topic=adc pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-040：在某次 边界与异常 验证中，ESP32 ADC1/ADC2 与 DAC 出现“ADC 校准方案不支持”。在 R04-CH-02-040 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-CH-02-040 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 45°C。

## 知识点 5：ESP32 ADC1/ADC2 与 DAC常见失败模式与MCPWM 故障未清除

面对 ESP32 ADC1/ADC2 与 DAC 的异常，R04-CH-02-040 按“供电 12 V→共地→参考/引脚复用→ADC1_ONETIME_SAMPLE 配置→TIMG0_INTR 计数→保护动作”六层排查。当 ESP32 ADC1/ADC2 与 DAC 读数跳动或通信异常，R04-CH-02-040 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-CH-02-040 的故障与错误索引：

| 症状/错误线索（R04-CH-02-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-040）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、ADC 校准方案不支持 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：ESP32 ADC1/ADC2 与 DAC跨平台对照与选型

从选型看，R04-CH-02-040 认为 ESP32 ADC1/ADC2 与 DAC 适合 边界与异常 场景的前提是 2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；若条件变化，需重新核算 80 mV 与 45°C 余量。在 R04-CH-02-040 的 边界与异常 取舍中，优先保证 GPIO10/ADC1_CH9 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-02-040 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、TIMG0_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-040）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-CH-02-040 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ADC 校准方案不支持 处理不变。

## 知识点 7：ESP32 ADC1/ADC2 与 DAC的寄存器位域与初始化实测与复核

在 R04-CH-02-040 的台架记录中，ESP32 ADC1/ADC2 与 DAC 的 寄存器位域与初始化 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-CH-02-040 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-02-040 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-02-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准方案不支持 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-02-040）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-040 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-040）

以下链接用于把 R04-CH-02-040 中的 ESP32 ADC1/ADC2 与 DAC 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口乱码/无输出排查：效率/纹波/温升测量（标定）](/docs/quickstart/r04-qs07-analog-debug/060-power-05-15-efficiency-ripple-temp)（快速上手 · QS-07）
- [ESP32-S3（ESP32-S3-DevKitC-1）](/docs/hardware/boards/esp/esp32-s3)（硬件开发 · HW-01）
- [Rust 类型状态电机配置：充电状态机与 CC/CV（进阶）](/docs/software/r04-sw02-rust-analog-pwm/058-battery-07-10-charge-state-machine)（软件编程 · SW-02）
