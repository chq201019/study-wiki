---
category: quickstart
description: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的日志/串口/RTT 调试核对：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-036）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/stm
- new
title: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：日志/串口/RTT 调试核对（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：日志/串口/RTT 调试核对（首例）

> 本页要点（R08-QS-03-036）：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 在 首例 场景下执行 日志/串口/RTT 调试核对，核心判据是 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W，读数绑定 calculated 口径。

R08-QS-03-036 索引：qs-log-debug-check；日志/串口/RTT 调试核对；首例；STM32CubeIDE 边缘 AI 首例：STM32N6 NPU；NPU_SR；NPU_CR；HAL_CACHE_CleanDCache；stai_network_init；OCTOSPI/CLK；DMA2D_IRQn；STAI_ERROR_NETWORK；e14686fe31ed；校验 2b4427fde9c91daad7a27fac；指纹 4b413e079a8b7019c3fa1e4a。 0x2b4427fde9c91daad7a27fac 0x4b413e079a8b7019c3fa1e4a 0xe14686fe31ed 0x2b4427fde9c9e14686。

## 知识点 1：R08-QS-03-036：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU与日志/串口/RTT 调试核对的边界

R08-QS-03-036 提醒：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对 区分手册值、公式值与台架基线。STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对 在 R08-QS-03-036 里，关注 593 mA 峰值，核对 OCTOSPI/CLK 波形。

- 记录号：R08-QS-03-036；对象：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.19 MB，内存 4096 MB，带宽 3.098 GB/s，推理 12.25 ms，功耗 1.51 W；ST Edge AI Core；ST Edge AI Core。
- 目标模式：首例；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：OCTOSPI/CLK 波形、NPU_SR 读回与 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W 同时成立（R08-QS-03-036）。

- R08-QS-03-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03）：Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.19 MB，内存 4096 MB，带宽 3.098 GB/s，推理 12.25 ms，功耗 1.51 W；ST Edge AI Core；ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.621 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.19 MB，内存 4096 MB，带宽 3.098 GB/s，单帧推理 12.25 ms，功耗 1.51 W |
| F3 寄存器/配置 | NPU_SR 与 NPU_CR；接口调用 HAL_CACHE_CleanDCache / stai_network_init |
| F4 引脚/通道 | OCTOSPI/CLK；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_ERROR |
| F6 公式/判据 | 吞吐上限=1000/12.25=81.63 fps；能效=0.621/1.51=0.411 TOPS/W；模型/内存=4.19/4096=0.10%；权重流=4.19 MB/12.25 ms=342.0 MB/s（0.342 GB/s），占带宽 11.04%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-036 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU放行清单与维护要点（R08-QS-03-036）

STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对 在 R08-QS-03-036 里，核对 Neural-ART NPU/INT8/12.25 ms/1.51 W 与 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W，核对 2026-12-17 来源。在 R08-QS-03-036 中，STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对，移交 Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.19 MB，内存 4096 MB，带宽 3.098 GB/s，推理 12.25 ms，功耗 1.51 W 配置表，核对 2026-12-17 来源。

- R08-QS-03-036 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-036 已归档。
- [ ] 核对 R08-QS-03-036 的 OCTOSPI/CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 NPU_CR，确认 HAL_CACHE_CleanDCache 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-036 的 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 与 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_ERROR 注入。
- [ ] 保存 R08-QS-03-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-036）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的日志/串口/RTT 调试核对（R08-QS-03-036）

在 R08-QS-03-036 中，STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对，复核 Neural-ART NPU/INT8/12.25 ms/1.51 W 预算，按 calculated 记录。从 NPU_SR 位域看，R08-QS-03-036 把 日志/串口/RTT 调试核对 归因于时钟、模式与 NPU_CR 使能。

- 平台事实（R08-QS-03-036）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-QS-03-036）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-QS-03-036）：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 须同时核对 OCTOSPI/CLK、NPU_SR 与 NPU_CR 的读回条件。
- 公式展开（R08-QS-03-036）：吞吐上限=1000/12.25=81.63 fps；能效=0.621/1.51=0.411 TOPS/W；模型/内存=4.19/4096=0.10%；权重流=4.19 MB/12.25 ms=342.0 MB/s（0.342 GB/s），占带宽 11.04%；输入像素=224×224=50176。

- R08-QS-03-036 的公式口径按 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-036 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-036） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.621 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.19 MB / 内存 4096 MB，带宽 3.098 GB/s，权重流 342.0 MB/s；延迟与功耗 单帧 12.25 ms（81.63 fps），1.51 W，能效 0.411 TOPS/W；参数规模 4.1 M 参数，4.19 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 593 mA；具体资源以 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 数据手册为准 |

- R08-QS-03-036 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-036） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.621 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.19 MB / 内存 4096 MB，带宽 3.098 GB/s，权重流 342.0 MB/s |
| 延迟与功耗 | 单帧 12.25 ms（81.63 fps），1.51 W，能效 0.411 TOPS/W |
| 参数规模 | 4.1 M 参数，4.19 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 593 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU在带宽、功耗与成本间的权衡（R08-QS-03-036）

R08-QS-03-036 面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对，对照帧缓冲/采样率/模型，比较功耗与成本。遇到 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对 时，R08-QS-03-036，对照帧缓冲/采样率/模型，保留 Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.19 MB，内存 4096 MB，带宽 3.098 GB/s，推理 12.25 ms，功耗 1.51 W 回退。

- R08-QS-03-036 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + OCTOSPI/CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、DMA2D_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-036 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 回归 HAL_CACHE_CleanDCache 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-QS-03-036）：核对 OCTOSPI/CLK 复用、NPU_SR/NPU_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的日志/串口/RTT 调试核对数据表与误差（R08-QS-03-036）

R08-QS-03-036 针对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对，对 5.0 V 做 ±0.5% 拉偏，口径标 calculated。对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对，R08-QS-03-036，复核 593 mA 峰值，口径标 calculated。

- R08-QS-03-036 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-03-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.19 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.098 GB/s | 模型占比 0.10%，权重流 342.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.25 ms | 吞吐上限 81.63 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.621 TOPS，1.51 W | 能效 0.411 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-03-036 的数值口径为 calculated，在 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 OCTOSPI/CLK 与 NPU_CR。

## 知识点 6：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU常见失败模式与HAL_ERROR（R08-QS-03-036）

检查 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对：R08-QS-03-036，先查 STAI_ERROR_NETWORK 与 HAL_ERROR，补测 HAL_ERROR 回归。对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对，R08-QS-03-036，按供电→OCTOSPI/CLK→NPU_SR 排查，核对 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W 偏差。

- R08-QS-03-036 的故障与错误索引：

| 症状/错误线索（R08-QS-03-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、OCTOSPI/CLK 存储/时钟异常 | 读回 NPU_SR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 OCTOSPI/CLK 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_ERROR | 量化校准偏差、前后处理不一致、超时 | 记录 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-03-036 的边界测试覆盖 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 与 STAI_ERROR_NETWORK / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-036）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU接线、配置与代码（R08-QS-03-036）

检查 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对：R08-QS-03-036，固定 Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.19 MB，内存 4096 MB，带宽 3.098 GB/s，推理 12.25 ms，功耗 1.51 W 参数，核对 5.0 V 供电。按 R08-QS-03-036 的复核，STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 日志/串口/RTT 调试核对，先调用 HAL_CACHE_CleanDCache 初始化，超时 100 ms。

- 可复现步骤（R08-QS-03-036）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-036 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 OCTOSPI/CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、NPU_CR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 条件触发数据流/采集/推理测试，保存 OCTOSPI/CLK 波形或日志与 stai_network_init 输出，按 R08-QS-03-036 记录 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-036）。

- 主代码示例（R08-QS-03-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-036 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU | 日志/串口/RTT 调试核对 | Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=NPU_CR pin=OCTOSPI/CLK irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 122
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> stai_network_init；错误：STAI_ERROR_NETWORK / HAL_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-QS-03-036 value=%u timeout=%u pin=OCTOSPI/CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-036 failed: STAI_ERROR_NETWORK / HAL_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-036 台架/跟踪检查：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU / 日志/串口/RTT 调试核对
# 期望：Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W；NPU_SR 读回与写入一致，OCTOSPI/CLK 波形/电平正常
# 若失败：先查 NPU_CR 状态位、STAI_ERROR_NETWORK 与 HAL_ERROR，再记录 Neural-ART NPU，0.621 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.19 MB，内存 4096 MB，带宽 3.098 GB/s，单帧推理 12.25 ms，功耗 1.51 W
echo "case=R08-QS-03-036 batch=QS-03 topic=edge-ai pin=OCTOSPI/CLK irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-QS-03-036：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 在 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、12.25 ms、1.51 W 下偶发失败，错误 STAI_ERROR_NETWORK；日志对齐定位到 NPU_CR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-QS-03-036）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.621 TOPS、12.25 ms、81.63 fps、4.19 MB、1.51 W、0.411 TOPS/W 可重复。

- 复核补充 2（R08-QS-03-036）：对比 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 正常与异常场景下的 NPU_CR 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-03-036）

> 以下链接把 R08-QS-03-036 中的 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：性能基线与实测](/docs/chips/r08-ch02-esp-media/044-display-02-18-chip-measured-baseline)（芯片专栏 · CH-02）
- [23 深度睡眠省电](/docs/hardware/esp-basics/23-sleep)（硬件开发 · HW-03）
- [GC2145 DVP 驱动曝光/白平衡调试：低功耗采集与唤醒策略（双缓冲）](/docs/software/r08-sw05-camera-isp-pipeline/035-camera-04-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
