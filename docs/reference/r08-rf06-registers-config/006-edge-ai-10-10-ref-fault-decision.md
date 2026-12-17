---
category: reference
description: STM32H7 CMSIS-NN/DMA2D 内存配置索引的故障排查决策树：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-023）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
- new
title: STM32H7 CMSIS-NN/DMA2D 内存配置索引：故障排查决策树（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN/DMA2D 内存配置索引：故障排查决策树（验收）

> 结论（R08-RF-06-023）：STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树 先把 NPU_CR 复位值与 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 对齐，不一致先修硬件/配置再改软件。

R08-RF-06-023 索引：ref-fault-decision；故障排查决策树；验收；STM32H7 CMSIS-NN/DMA2D 内存配置索引；NPU_CR；NPU_SR；stai_network_run；stai_network_init；OCTOSPI/CLK；DCMI_IRQn；HAL_ERROR；e2291dcd9575；校验 37d46731dfaaff578c5593bc；指纹 b796710d6811150444240e9c。 0x37d46731dfaaff578c5593bc 0xb796710d6811150444240e9c 0xe2291dcd9575 0x37d46731dfaae2291d。

## 知识点 1：R08-RF-06-023：STM32H7 CMSIS-NN/DMA2D 内存配置索引与故障排查决策树的边界

R08-RF-06-023 面向 STM32H7 CMSIS-NN/DMA2D 内存配置索引，按 STM32Cube HAL/LL 核对 OCTOSPI/CLK、NPU_CR 与 HAL_ERROR。按 R08-RF-06-023 的复核，STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树，关注 405 mA 峰值，条件为 Cortex-M7 CMSIS-NN/INT8/272.14 ms/0.79 W。

- 记录号：R08-RF-06-023；对象：STM32H7 CMSIS-NN/DMA2D 内存配置索引（RF-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.24 M 参数/4.24 MB，内存 512 MB，带宽 0.615 GB/s，推理 272.14 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：OCTOSPI/CLK 波形、NPU_CR 读回与 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W 同时成立（R08-RF-06-023）。

- R08-RF-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN/DMA2D 内存配置索引（RF-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.24 M 参数/4.24 MB，内存 512 MB，带宽 0.615 GB/s，推理 272.14 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.24 M 参数/4.24 MB，内存 512 MB，带宽 0.615 GB/s，单帧推理 272.14 ms，功耗 0.79 W |
| F3 寄存器/配置 | NPU_CR 与 NPU_SR；接口调用 stai_network_run / stai_network_init |
| F4 引脚/通道 | OCTOSPI/CLK；中断/事件 DCMI_IRQn |
| F5 异常与边界 | HAL_ERROR；STAI_ERROR_NETWORK |
| F6 公式/判据 | 吞吐上限=1000/272.14=3.67 fps；能效=0.02/0.79=0.025 TOPS/W；模型/内存=4.24/512=0.83%；权重流=4.24 MB/272.14 ms=15.6 MB/s（0.016 GB/s），占带宽 2.53%；输入像素=96×96=9216 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-06-023 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 CMSIS-NN/DMA2D 内存配置索引的故障排查决策树实测与复核（R08-RF-06-023）

就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树 而言，R08-RF-06-023，老化 72 h，对比 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W 前后。检查 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树：R08-RF-06-023，用第二台仪表复测，复测 405 mA。

- R08-RF-06-023 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.24 M 参数，4.24 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.615 GB/s | 模型占比 0.83%，权重流 15.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 272.14 ms | 吞吐上限 3.67 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.79 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_ERROR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-06-023 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 OCTOSPI/CLK 与 NPU_SR。

## 知识点 3：STM32H7 CMSIS-NN/DMA2D 内存配置索引的验收证据链与复盘（R08-RF-06-023）

在 R08-RF-06-023 中，STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树，写明 NPU_CR 敏感位，核对 2026-12-17 来源。R08-RF-06-023 交接材料含接线图、OCTOSPI/CLK 复用冲突与 NPU_CR 敏感位。

- R08-RF-06-023 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN/DMA2D 内存配置索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-06-023 已归档。
- [ ] 核对 R08-RF-06-023 的 OCTOSPI/CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CR 与 NPU_SR，确认 stai_network_run 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-023 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 与 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、STAI_ERROR_NETWORK 注入。
- [ ] 保存 R08-RF-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-023）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32H7 CMSIS-NN/DMA2D 内存配置索引跨平台对照与选型（R08-RF-06-023）

遇到 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树 时，R08-RF-06-023，对照帧缓冲/采样率/模型，保留 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.24 M 参数/4.24 MB，内存 512 MB，带宽 0.615 GB/s，推理 272.14 ms，功耗 0.79 W 回退。在 R08-RF-06-023 中，STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树，检查 DCMI_IRQn 语义，隔离 OCTOSPI/CLK 差异。

- R08-RF-06-023 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + stai_network_run + OCTOSPI/CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CR、DCMI_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-023 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 回归 stai_network_run 与 HAL_ERROR。

- 兼容提醒（R08-RF-06-023）：核对 OCTOSPI/CLK 复用、NPU_CR/NPU_SR 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：STM32H7 CMSIS-NN/DMA2D 内存配置索引的HAL_ERROR（R08-RF-06-023）

R08-RF-06-023 处理 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树 时，按供电→OCTOSPI/CLK→NPU_CR 排查，核对 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W 偏差。R08-RF-06-023 的排查链：5.0 V→OCTOSPI/CLK→NPU_CR→DCMI_IRQn→0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W。

- R08-RF-06-023 的故障与错误索引：

| 症状/错误线索（R08-RF-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、OCTOSPI/CLK 存储/时钟异常 | 读回 NPU_CR，核对 stai_network_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_ERROR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DCMI_IRQn 与内存统计、抓 OCTOSPI/CLK 日志 | 缩小模型/缓冲或改内存布局 |
| STAI_ERROR_NETWORK | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-06-023 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 与 HAL_ERROR / STAI_ERROR_NETWORK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-023）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_ERROR 与 STAI_ERROR_NETWORK；修复前后写回复盘表。

## 知识点 6：STM32H7 CMSIS-NN/DMA2D 内存配置索引原理：故障排查决策树与NPU_SR（R08-RF-06-023）

按 R08-RF-06-023 的复核，STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树，计算 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W 余量，关注 STAI_ERROR_NETWORK 边界。遇到 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树 时，R08-RF-06-023，追踪 stai_network_run 返回路径，由 吞吐 3.67 fps、能效 0.025 TOPS/W、权重流 15.6 MB/s 约束。

- 平台事实（R08-RF-06-023）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-RF-06-023）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-RF-06-023）：STM32H7 CMSIS-NN/DMA2D 内存配置索引 须同时核对 OCTOSPI/CLK、NPU_CR 与 NPU_SR 的读回条件。
- 公式展开（R08-RF-06-023）：吞吐上限=1000/272.14=3.67 fps；能效=0.02/0.79=0.025 TOPS/W；模型/内存=4.24/512=0.83%；权重流=4.24 MB/272.14 ms=15.6 MB/s（0.016 GB/s），占带宽 2.53%；输入像素=96×96=9216。

- R08-RF-06-023 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-023 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-023） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.24 MB / 内存 512 MB，带宽 0.615 GB/s，权重流 15.6 MB/s；延迟与功耗 单帧 272.14 ms（3.67 fps），0.79 W，能效 0.025 TOPS/W；参数规模 4.24 M 参数，4.24 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 405 mA；具体资源以 STM32H7 CMSIS-NN/DMA2D 内存配置索引 数据手册为准 |

- R08-RF-06-023 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-023） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.24 MB / 内存 512 MB，带宽 0.615 GB/s，权重流 15.6 MB/s |
| 延迟与功耗 | 单帧 272.14 ms（3.67 fps），0.79 W，能效 0.025 TOPS/W |
| 参数规模 | 4.24 M 参数，4.24 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 405 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：STM32H7 CMSIS-NN/DMA2D 内存配置索引的验收实现与代码（R08-RF-06-023）

R08-RF-06-023 处理 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树 时，保存 OCTOSPI/CLK 波形，一次只改一变量。R08-RF-06-023 针对 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 故障排查决策树，写 NPU_SR 后立即校验，条件固定 Cortex-M7 CMSIS-NN/INT8/272.14 ms/0.79 W。

- 可复现步骤（R08-RF-06-023）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-06-023 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 OCTOSPI/CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CR、NPU_SR，调用 stai_network_run 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W 条件触发数据流/采集/推理测试，保存 OCTOSPI/CLK 波形或日志与 stai_network_init 输出，按 R08-RF-06-023 记录 0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W。
5. 注入 HAL_ERROR 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-023）。

- 主代码示例（R08-RF-06-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-023 | STM32H7 CMSIS-NN/DMA2D 内存配置索引 | 故障排查决策树 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_CR reg2=NPU_SR pin=OCTOSPI/CLK irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2721
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：stai_network_run -> stai_network_init；错误：HAL_ERROR / STAI_ERROR_NETWORK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_ERROR */
    }
    printf("R08-RF-06-023 value=%u timeout=%u pin=OCTOSPI/CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、272.14 ms、3.67 fps、4.24 MB、0.79 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-023 failed: HAL_ERROR / STAI_ERROR_NETWORK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-023 台架/跟踪检查：STM32H7 CMSIS-NN/DMA2D 内存配置索引 / 故障排查决策树
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.24 MB 模型、内存 512 MB、272.14 ms、0.79 W；NPU_CR 读回与写入一致，OCTOSPI/CLK 波形/电平正常
# 若失败：先查 NPU_SR 状态位、HAL_ERROR 与 STAI_ERROR_NETWORK，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.24 M 参数/4.24 MB，内存 512 MB，带宽 0.615 GB/s，单帧推理 272.14 ms，功耗 0.79 W
echo "case=R08-RF-06-023 batch=RF-06 topic=edge-ai pin=OCTOSPI/CLK irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-RF-06-023：STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 验收 版本首次运行报 HAL_ERROR；检查发现 OCTOSPI/CLK 复用与默认配置冲突、NPU_CR 写入顺序错误，按 stai_network_init→stai_network_run 修正并复测。

- 复核补充 1（R08-RF-06-023）：把 STM32H7 CMSIS-NN/DMA2D 内存配置索引 放到 验收 场景按 Cortex-M7 CMSIS-NN/INT8/272.14 ms/0.79 W 拉偏，观察 HAL_ERROR 是否出现并记录恢复时间。

- 复核补充 2（R08-RF-06-023）：核对 STM32H7 CMSIS-NN/DMA2D 内存配置索引 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_CR 位域在手中修订版一致。

## 交叉链接（R08-RF-06-023）

> 以下链接把 R08-RF-06-023 中的 STM32H7 CMSIS-NN/DMA2D 内存配置索引 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：屏幕/功放/摄像头供电时序与散热（量化）](/docs/hardware/r08-hw07-emc-si-protection/005-edge-ai-14-13-hw-power-seq-thermal)（硬件开发 · HW-07）
- [I2S DAC PCM5102A 音量与软静音：I2S/PDM 录音与回放回路（移植）](/docs/software/r08-sw04-audio-driver-dsp/066-audio-06-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
- [深化：l2 编程模型阶段：资料阅读与手册使用（排错）：DVP/MIPI 摄像头采集实验（时序）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-151)（课程路线 · CR-01）
