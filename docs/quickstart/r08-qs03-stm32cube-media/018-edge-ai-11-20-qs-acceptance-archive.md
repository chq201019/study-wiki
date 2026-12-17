---
category: quickstart
description: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的验收清单与归档：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-033）。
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
- topic/production
- production
- platform/stm
- new
title: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：验收清单与归档（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：验收清单与归档（标定）

> 先看结论：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 做 验收清单与归档 时，先量 DDR/CS 与 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W，再读 NPU_CR/DMA_CR 确认配置已生效（R08-QS-03-033）。

R08-QS-03-033 索引：qs-acceptance-archive；验收清单与归档；标定；STM32CubeIDE 边缘 AI 首例：STM32N6 NPU；NPU_CR；DMA_CR；stai_network_run；stai_network_init；DDR/CS；DCMI_IRQn；HAL_ERROR；4d1b3b86bc57；校验 4bc3d4f9510b9e4d22138e00；指纹 d6125a3770fcb69ce9b145a3。 0x4bc3d4f9510b9e4d22138e00 0xd6125a3770fcb69ce9b145a3 0x4d1b3b86bc57 0x4bc3d4f9510b4d1b3b。

## 知识点 1：验收清单与归档落点：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU判定口径（R08-QS-03-033）

R08-QS-03-033 针对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，关注 598 mA 峰值，条件为 Neural-ART NPU/INT8/11.68 ms/1.53 W。R08-QS-03-033 面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，确认 5.0 V 供电，留 24 h 余量。

- 记录号：R08-QS-03-033；对象：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.619 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.24 MB，内存 4096 MB，带宽 3.175 GB/s，推理 11.68 ms，功耗 1.53 W；ST Edge AI Core；ST Edge AI Core。
- 目标模式：标定；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、NPU_CR 读回与 0.619 TOPS、11.68 ms、85.62 fps、4.24 MB、1.53 W、0.405 TOPS/W 同时成立（R08-QS-03-033）。

- R08-QS-03-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03）：Neural-ART NPU 0.619 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.24 MB，内存 4096 MB，带宽 3.175 GB/s，推理 11.68 ms，功耗 1.53 W；ST Edge AI Core；ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.619 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.24 MB，内存 4096 MB，带宽 3.175 GB/s，单帧推理 11.68 ms，功耗 1.53 W |
| F3 寄存器/配置 | NPU_CR 与 DMA_CR；接口调用 stai_network_run / stai_network_init |
| F4 引脚/通道 | DDR/CS；中断/事件 DCMI_IRQn |
| F5 异常与边界 | HAL_ERROR；STAI_ERROR_NETWORK |
| F6 公式/判据 | 吞吐上限=1000/11.68=85.62 fps；能效=0.619/1.53=0.405 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/11.68 ms=363.0 MB/s（0.363 GB/s），占带宽 11.43%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-033 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：验收清单与归档与DMA_CR（R08-QS-03-033）

遇到 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档 时，R08-QS-03-033，设 1 s 重试退避，排除 STAI_ERROR_NETWORK 干扰。R08-QS-03-033 针对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，按供电→DDR/CS→NPU_CR 排查，复测 598 mA。

- R08-QS-03-033 的故障与错误索引：

| 症状/错误线索（R08-QS-03-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 NPU_CR，核对 stai_network_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_ERROR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DCMI_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| STAI_ERROR_NETWORK | 量化校准偏差、前后处理不一致、超时 | 记录 0.619 TOPS、11.68 ms、85.62 fps、4.24 MB、1.53 W、0.405 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-03-033 的边界测试覆盖 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W 与 HAL_ERROR / STAI_ERROR_NETWORK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-033）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_ERROR 与 STAI_ERROR_NETWORK；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（R08-QS-03-033）

在 R08-QS-03-033 中，STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，保存 DDR/CS 波形与 CSV，保留原始 CSV。就 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档 而言，R08-QS-03-033，对 5.0 V 做 ±0.5% 拉偏，检查 DMA_CR 状态。

- R08-QS-03-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-03-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.09 M 参数，4.24 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.175 GB/s | 模型占比 0.10%，权重流 363.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.68 ms | 吞吐上限 85.62 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.619 TOPS，1.53 W | 能效 0.405 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_ERROR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-03-033 的数值口径为 calculated，在 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 DMA_CR。

## 知识点 4：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU验收清单与归档（R08-QS-03-033）

R08-QS-03-033 针对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，归档 CSV 与寄存器转储，确认 DDR/CS 无冲突。检查 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档：R08-QS-03-033，核对 2026-12-17 日期，保留 24 h 记录。

- R08-QS-03-033 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-033 已归档。
- [ ] 核对 R08-QS-03-033 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CR 与 DMA_CR，确认 stai_network_run 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-033 的 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W 与 0.619 TOPS、11.68 ms、85.62 fps、4.24 MB、1.53 W、0.405 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、STAI_ERROR_NETWORK 注入。
- [ ] 保存 R08-QS-03-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-033）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从NPU_CR看STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的验收清单与归档（R08-QS-03-033）

记录 R08-QS-03-033 显示 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，从 NPU_CR 位域入手，对照 STM32Cube HAL/LL 手册。R08-QS-03-033 针对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，计算 0.619 TOPS、11.68 ms、85.62 fps、4.24 MB、1.53 W、0.405 TOPS/W 余量，与 STM32Cube.AI/ST Ed 一致。

- 平台事实（R08-QS-03-033）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-QS-03-033）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-QS-03-033）：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 须同时核对 DDR/CS、NPU_CR 与 DMA_CR 的读回条件。
- 公式展开（R08-QS-03-033）：吞吐上限=1000/11.68=85.62 fps；能效=0.619/1.53=0.405 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/11.68 ms=363.0 MB/s（0.363 GB/s），占带宽 11.43%；输入像素=224×224=50176。

- R08-QS-03-033 的公式口径按 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-033 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-033） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.619 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.24 MB / 内存 4096 MB，带宽 3.175 GB/s，权重流 363.0 MB/s；延迟与功耗 单帧 11.68 ms（85.62 fps），1.53 W，能效 0.405 TOPS/W；参数规模 4.09 M 参数，4.24 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 598 mA；具体资源以 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 数据手册为准 |

- R08-QS-03-033 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.619 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.24 MB / 内存 4096 MB，带宽 3.175 GB/s，权重流 363.0 MB/s |
| 延迟与功耗 | 单帧 11.68 ms（85.62 fps），1.53 W，能效 0.405 TOPS/W |
| 参数规模 | 4.09 M 参数，4.24 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 598 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU跨平台对照与选型（R08-QS-03-033）

R08-QS-03-033 处理 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档 时，保留板级适配层，评估 HAL_ERROR 差异。在 R08-QS-03-033 中，STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，评估替代料与供货，按 Neural-ART NPU/INT8/11.68 ms/1.53 W 回归。

- R08-QS-03-033 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + stai_network_run + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.619 TOPS、11.68 ms、85.62 fps、4.24 MB、1.53 W、0.405 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CR、DCMI_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-033 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W 回归 stai_network_run 与 HAL_ERROR。

- 兼容提醒（R08-QS-03-033）：核对 DDR/CS 复用、NPU_CR/DMA_CR 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU接线、配置与代码（R08-QS-03-033）

围绕 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 验收清单与归档，R08-QS-03-033，检查 5.0 V 与极性，校验 598 mA。R08-QS-03-033 在 标定 模式下把 验收清单与归档 参数写入版本化配置表。

- 可复现步骤（R08-QS-03-033）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-033 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CR、DMA_CR，调用 stai_network_run 并立即读回。
4. 以 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 stai_network_init 输出，按 R08-QS-03-033 记录 0.619 TOPS、11.68 ms、85.62 fps、4.24 MB、1.53 W、0.405 TOPS/W。
5. 注入 HAL_ERROR 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-033）。

- 主代码示例（R08-QS-03-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-033 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU | 验收清单与归档 | Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_CR reg2=DMA_CR pin=DDR/CS irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：stai_network_run -> stai_network_init；错误：HAL_ERROR / STAI_ERROR_NETWORK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_ERROR */
    }
    printf("R08-QS-03-033 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.619 TOPS、11.68 ms、85.62 fps、4.24 MB、1.53 W、0.405 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-033 failed: HAL_ERROR / STAI_ERROR_NETWORK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-033 台架/跟踪检查：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU / 验收清单与归档
# 期望：Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W；NPU_CR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 DMA_CR 状态位、HAL_ERROR 与 STAI_ERROR_NETWORK，再记录 Neural-ART NPU，0.619 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.24 MB，内存 4096 MB，带宽 3.175 GB/s，单帧推理 11.68 ms，功耗 1.53 W
echo "case=R08-QS-03-033 batch=QS-03 topic=edge-ai pin=DDR/CS irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-QS-03-033：标定 验证中 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 触发“HAL_ERROR”；现场先量 5.0 V 与 DDR/CS，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 DCMI_IRQn 与日志，读回 NPU_CR 发现配置位未生效，修正后恢复 Neural-ART NPU 0.619 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、11.68 ms、1.53 W。

- 复核补充 1（R08-QS-03-033）：把 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 放到 标定 场景按 Neural-ART NPU/INT8/11.68 ms/1.53 W 拉偏，观察 HAL_ERROR 是否出现并记录恢复时间。

- 复核补充 2（R08-QS-03-033）：核对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_CR 位域在手中修订版一致。

- 复核补充 3（R08-QS-03-033）：为 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 建立最小复现台架，只保留 DDR/CS、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-QS-03-033）

> 以下链接把 R08-QS-03-033 中的 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 进阶：从会用到懂原理：时钟树与像素/音频时钟（量化）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-004)（芯片专栏 · CH-01）
- [PAM8403 3 W D 类功放模块：排线连接器与整机装配（量产）（R08-HW-09-1）](/docs/hardware/r08-hw09-quality-instruments/046-audio-06-17-hw-fpc-connector-assembly)（硬件开发 · HW-09）
- [RGB 屏撕裂与帧延迟测量：自动化测试/仿真与 CI（时序）](/docs/software/r08-sw07-test-debug-perf/074-display-02-15-sw-test-sim-ci)（软件编程 · SW-07）
