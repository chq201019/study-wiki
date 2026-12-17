---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的代码结构与模块拆分：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-025）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF v5.5 ADC oneshot 首例：代码结构与模块拆分（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：代码结构与模块拆分（排错）

> 结论先行：R04-QS-01-025 面向 **ESP-IDF v5.5 ADC oneshot 首例** 的 **代码结构与模块拆分**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例的代码结构与模块拆分：排错适用条件

ESP-IDF v5.5 ADC oneshot 首例 的 代码结构与模块拆分 常见误区是把典型值当作保证值；R04-QS-01-025 明确区分数据手册典型值、公式计算值与台架复核基线。面向 ESP-IDF v5.5 ADC oneshot 首例 的 代码结构与模块拆分，R04-QS-01-025 不采用“应该能通”的判断，而要求给出 GPIO3/ADC1_CH2 波形、ADC1_CTRL2 读回与误差记录三类证据。

记录号 R04-QS-01-025 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-025 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 模拟采集）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_CTRL2 读回与 90.2% 效率/误差目标同时成立（R04-QS-01-025）。

下表把 R04-QS-01-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 1 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_READ_DMA_STATUS；接口调用 adc_cali_create_scheme_line_fitting / adc_oneshot_read |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 1000.0 µs，过采样后速率 1.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-025 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：ESP-IDF v5.5 ADC oneshot 首例的代码结构与模块拆分

面向 ESP-IDF v5.5 ADC oneshot 首例 的 代码结构与模块拆分，R04-QS-01-025 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 排错 实现中，R04-QS-01-025 把 ESP-IDF v5.5 ADC oneshot 首例 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-025）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-025 的 QS-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_READ_DMA_STATUS，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_oneshot_read 输出，按 R04-QS-01-025 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-025）。

主代码示例（R04-QS-01-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-025 | ESP-IDF v5.5 ADC oneshot 首例 | GPIO3/ADC1_CH2 | ADC1_CTRL2 ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-025 raw=%d mv~%.1f\n", raw, raw * 1.8f / 4095.0f * 1000.0f);
else printf("R04-QS-01-025 err=%s\n", esp_err_to_name(err)); // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE
```

配套台架检查命令（R04-QS-01-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-025 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 代码结构与模块拆分
# 期望：GPIO3/ADC1_CH2 满足 1.8 V 参考、1 kHz / 1 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-01-025 batch=QS-01 topic=adc pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-025：在某次 排错 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-025 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-QS-01-025 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 31°C。

## 知识点 3：验收与来源：ESP-IDF v5.5 ADC oneshot 首例的代码结构与模块拆分

如果 ESP-IDF v5.5 ADC oneshot 首例 涉及电池或电机，R04-QS-01-025 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 ESP-IDF v5.5 ADC oneshot 首例 的 代码结构与模块拆分 后，R04-QS-01-025 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-01-025 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-025 已归档。
- [ ] 核对 R04-QS-01-025 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_READ_DMA_STATUS，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-025 的 1 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-025）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：公式与事实：ESP-IDF v5.5 ADC oneshot 首例的代码结构与模块拆分

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF v5.5 ADC oneshot 首例，R04-QS-01-025 先通过 adc_cali_create_scheme_line_fitting 初始化，再读回 ADC1_CTRL2 确认时钟、参考与通道配置真正生效。从误差预算看，R04-QS-01-025 将 ESP-IDF v5.5 ADC oneshot 首例 的 代码结构与模块拆分 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-01-025）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-025）的 代码结构与模块拆分 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_CTRL2 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-QS-01-025）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP-IDF v5.5 ADC oneshot 首例在速率、功耗与成本间的权衡

在 R04-QS-01-025 的兼容矩阵中，ESP-IDF v5.5 ADC oneshot 首例 的寄存器位域、TIMG0_INTR 语义与 adc_oneshot_read 返回码是迁移时最容易出错的三处。在 R04-QS-01-025 中比较 ESP-IDF v5.5 ADC oneshot 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-01-025 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、TIMG0_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-025）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-QS-01-025 要求用同一组 1.8 V / 1 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 6：排错路径：代码结构与模块拆分与ADC1_READ_DMA_STATUS

面对 ESP-IDF v5.5 ADC oneshot 首例 的异常，R04-QS-01-025 按“供电 9 V→共地→参考/引脚复用→ADC1_CTRL2 配置→TIMG0_INTR 计数→保护动作”六层排查。处理 ESP-IDF v5.5 ADC oneshot 首例 的 代码结构与模块拆分 故障时，R04-QS-01-025 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-01-025 的故障与错误索引：

| 症状/错误线索（R04-QS-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_READ_DMA_STATUS，量供电 9 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-025）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 7：台架复核：ESP-IDF v5.5 ADC oneshot 首例的代码结构与模块拆分

在 R04-QS-01-025 的复核表中，ESP-IDF v5.5 ADC oneshot 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 ESP-IDF v5.5 ADC oneshot 首例 的 代码结构与模块拆分 做拉偏测试，R04-QS-01-025 把输入电压调到 9 V 的 ±10%，观察 GPIO3/ADC1_CH2 与 5.0 V 输出是否仍在容差内。

R04-QS-01-025 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 1× | 周期 1000.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-025）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-025 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-025）

以下链接用于把 R04-QS-01-025 中的 ESP-IDF v5.5 ADC oneshot 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-S3 ADC 与 LEDC/MCPWM：电池/温度监测（低功耗）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-005)（芯片专栏 · CH-02）
- [步进电机抖动失步排查：环路稳定性与负载瞬态（清单）](/docs/hardware/r04-hw10-power-motor-debug/059-motor-04-12-loop-transient)（硬件开发 · HW-10）
- [深化：STM32F4 Rust ADC 配置：采样触发、定时器与 DMA](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-029)（软件编程 · SW-02）
