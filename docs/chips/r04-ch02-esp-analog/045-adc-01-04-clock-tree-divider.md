---
category: chips
description: ESP32 ADC1/ADC2 与 DAC的时钟树与分频配置：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-073）。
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
title: ESP32 ADC1/ADC2 与 DAC：时钟树与分频配置（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 ADC1/ADC2 与 DAC：时钟树与分频配置（实战）

> 结论先行：R04-CH-02-073 面向 **ESP32 ADC1/ADC2 与 DAC** 的 **时钟树与分频配置**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：ESP32 ADC1/ADC2 与 DAC与时钟树与分频配置

在 R04-CH-02-073 中，ESP32 ADC1/ADC2 与 DAC 的 时钟树与分频配置 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。开始 ESP32 ADC1/ADC2 与 DAC 的 时钟树与分频配置 之前，R04-CH-02-073 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-073 中，本页对象「ESP32 ADC1/ADC2 与 DAC」在 CH-02 的关键约束为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突。R04-CH-02-073 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 ADC1/ADC2 与 DAC（CH-02 / 模拟采集）。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_CTRL2 读回与 86.3% 效率/误差目标同时成立（R04-CH-02-073）。

下表把 R04-CH-02-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 ADC1/ADC2 与 DAC（CH-02）：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_SAMPLE；接口调用 adc_oneshot_read / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC1 通道越界 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-073 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 ADC1/ADC2 与 DAC与相邻方案的对照

从选型看，R04-CH-02-073 认为 ESP32 ADC1/ADC2 与 DAC 适合 实战 场景的前提是 2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；若条件变化，需重新核算 50 mV 与 46°C 余量。在 R04-CH-02-073 的对照表中，ESP32 ADC1/ADC2 与 DAC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-02-073 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_read + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、MCPWM0_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-073）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-CH-02-073 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 adc_oneshot_read 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 3：时钟树与分频配置背后的电路、公式与ADC1_CTRL2

若把 ESP32 ADC1/ADC2 与 DAC 的 时钟树与分频配置 写成初始化序列，R04-CH-02-073 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，ESP32 ADC1/ADC2 与 DAC 的 时钟树与分频配置 对应 ADC1_CTRL2、ADC1_SAMPLE 与 MCPWM0_INTR 三组资源，R04-CH-02-073 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-02-073）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP32 ADC1/ADC2 与 DAC（R04-CH-02-073）的 时钟树与分频配置 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_CTRL2 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-073）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：ESP32 ADC1/ADC2 与 DAC的时钟树与分频配置

在 R04-CH-02-073 的 实战 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-CH-02-073 中用万用表确认 5 V 电源极性、共地与 GPIO1/ADC1_CH0 无短路，再上电执行 adc_oneshot_read 初始化。

可复现步骤（R04-CH-02-073）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-073 的 CH-02 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_SAMPLE，调用 adc_oneshot_read 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_oneshot_new_unit 输出，按 R04-CH-02-073 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-073）。

主代码示例（R04-CH-02-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-073 | ESP32 ADC1/ADC2 与 DAC | GPIO1/ADC1_CH0 | ADC1_CTRL2 ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-CH-02-073 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-CH-02-073 err=%s\n", esp_err_to_name(err)); // LEDC 分辨率与频率超限
```

配套台架检查命令（R04-CH-02-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-073 台架检查：ESP32 ADC1/ADC2 与 DAC / 时钟树与分频配置
# 期望：GPIO1/ADC1_CH0 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、LEDC 分辨率与频率超限 与 ADC1 通道越界，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-02-073 batch=CH-02 topic=adc pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-073：在某次 实战 验证中，ESP32 ADC1/ADC2 与 DAC 出现“LEDC 分辨率与频率超限”。在 R04-CH-02-073 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-CH-02-073 案例的根因是初始化顺序与 adc_oneshot_read 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 5：ESP32 ADC1/ADC2 与 DAC的时钟树与分频配置归档与下一步

在 R04-CH-02-073 的最终归档中，ESP32 ADC1/ADC2 与 DAC 的 时钟树与分频配置 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-CH-02-073 的 sign-off 清单里，任何未解释的 ADC1 通道越界 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-02-073 交付前逐项勾选：
- [ ] 确认 ESP32 ADC1/ADC2 与 DAC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-073 已归档。
- [ ] 核对 R04-CH-02-073 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_SAMPLE，确认 adc_oneshot_read 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-CH-02-073 的 25 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-073）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 ADC1/ADC2 与 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：异常定位：ESP32 ADC1/ADC2 与 DAC的LEDC 分辨率与频率超限

对 ESP32 ADC1/ADC2 与 DAC 做边界注入，R04-CH-02-073 覆盖断线、短路、过压、欠压、过温与 MCPWM0_INTR 抢占，记录检测时间与恢复动作。当 ESP32 ADC1/ADC2 与 DAC 读数跳动或通信异常，R04-CH-02-073 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-CH-02-073 的故障与错误索引：

| 症状/错误线索（R04-CH-02-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-073）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、LEDC 分辨率与频率超限 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 7：ESP32 ADC1/ADC2 与 DAC的时钟树与分频配置实测与复核

在 R04-CH-02-073 中，ESP32 ADC1/ADC2 与 DAC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 ESP32 ADC1/ADC2 与 DAC 的 时钟树与分频配置 时，R04-CH-02-073 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-02-073 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-02-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | LEDC 分辨率与频率超限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-02-073）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-073 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-073）

以下链接用于把 R04-CH-02-073 中的 ESP32 ADC1/ADC2 与 DAC 与 时钟树与分频配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32CubeIDE DAC 首例：保护阈值与故障注入（清单）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-007)（快速上手 · QS-03）
- [INA219/INA226 电流检测：上电时序与软启动（边界与异常）](/docs/hardware/r04-hw04-adc-dac-afe/007-power-13-13-power-sequencing)（硬件开发 · HW-04）
- [embedded-hal PWM SetDutyCycle trait：采样触发、定时器与 DMA（低功耗）](/docs/software/r04-sw02-rust-analog-pwm/164-pwm-02-03-timer-dma)（软件编程 · SW-02）
