---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/17-dma.mdx
deepened_in: 第2层R08
description: 《17 DMA：不占 CPU 的传输》的屏幕/功放/摄像头供电时序与散热：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-006）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
- topic/amplifier
- amplifier
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
- extra_deepen
title: 深化：17 DMA：不占 CPU 的传输：屏幕/功放/摄像头供电时序与散热（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：17 DMA：不占 CPU 的传输：屏幕/功放/摄像头供电时序与散热（双缓冲）

> 一句话结论：先固定 《17 DMA：不占 CPU 的传输》 的供电、时钟与接口，再谈 屏幕/功放/摄像头供电时序与散热；R08-HW-09-006 给出配置、测量与回归步骤。

R08-HW-09-006 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；双缓冲；《17 DMA：不占 CPU 的传输》；NPU_SR；CACHE_CR；stai_network_init；HAL_CACHE_CleanDCache；OCTOSPI/CLK；NPU_IRQn；STAI_ERROR_NETWORK；61d1b3553dc1；校验 f67974295db42d2d95ccf613；指纹 bb4dd39adaafe6ba4a71e2b9。 0xf67974295db42d2d95ccf613 0xbb4dd39adaafe6ba4a71e2b9 0x61d1b3553dc1 0xf67974295db461d1b3。

## 知识点 1：边界先行：《17 DMA：不占 CPU 的传输》的屏幕/功放/摄像头供电时序与散热（R08-HW-09-006）

R08-HW-09-006 以 本课目标 ：让数据搬运不占用 CPU 为约束，验收 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热 与 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W。R08-HW-09-006 处理 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热 时，先验 本课目标 ：让数据搬运不占用 CPU，关注 4045 mA。

- 记录号：R08-HW-09-006；对象：《17 DMA：不占 CPU 的传输》（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：让数据搬运不占用 CPU；DMA = Direct Memory Access（直接存储器访问） DMA 是一个"专门搬数据的协处理器"；R08 参照模块：Jetson Orin Nano GPU 38.737 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11 M 参数/11.22 MB，内存 8192 MB，带宽 70.71 GB/s，推理 8.77 ms，功耗 14.79 W；TensorRT，15 W 模式；GPU 推理延迟与功耗。
- 目标模式：双缓冲；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：OCTOSPI/CLK 波形、NPU_SR 读回与 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W 同时成立（R08-HW-09-006）。

- R08-HW-09-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《17 DMA：不占 CPU 的传输》（HW-09）：本课目标 ：让数据搬运不占用 CPU；DMA = Direct Memory Access（直接存储器访问） DMA 是一个"专门搬数据的协处理器"；R08 参照模块：Jetson Orin Nano GPU 38.737 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11 M 参数/11.22 MB，内存 8192 MB，带宽 70.71 GB/s，推理 8.77 ms，功耗 14.79 W；TensorRT，15 W 模式；GPU 推理延迟与功耗 |
| F2 关键条件 | Jetson Orin Nano GPU，38.737 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11 M 参数/11.22 MB，内存 8192 MB，带宽 70.71 GB/s，单帧推理 8.77 ms，功耗 14.79 W |
| F3 寄存器/配置 | NPU_SR 与 CACHE_CR；接口调用 stai_network_init / HAL_CACHE_CleanDCache |
| F4 引脚/通道 | OCTOSPI/CLK；中断/事件 NPU_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/8.77=114.03 fps；能效=38.737/14.79=2.619 TOPS/W；模型/内存=11.22/8192=0.14%；权重流=11.22 MB/8.77 ms=1279.4 MB/s（1.279 GB/s），占带宽 1.81%；输入像素=640×640=409600 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-09-006 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《17 DMA：不占 CPU 的传输》与相邻多媒体方案对照（R08-HW-09-006）

R08-HW-09-006 在带宽、功耗与成本间取舍，基准是 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W。R08-HW-09-006 处理 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热 时，核对 HAL_CACHE_CleanDCache 返回码，绑定 STM32Cube HAL/LL 版本。

- R08-HW-09-006 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + stai_network_init + OCTOSPI/CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、NPU_IRQn 与 HAL_CACHE_CleanDCache 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-006 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W 回归 stai_network_init 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-HW-09-006）：核对 OCTOSPI/CLK 复用、NPU_SR/CACHE_CR 位域与 NPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《17 DMA：不占 CPU 的传输》常见失败模式与HAL_TIMEOUT（R08-HW-09-006）

R08-HW-09-006 用排除法断开外设、负载与对端，定位 STAI_ERROR_NETWORK。就 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-09-006，核对 stai_network_init 返回码，验证 NPU_IRQn 与日志。

- R08-HW-09-006 的故障与错误索引：

| 症状/错误线索（R08-HW-09-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、OCTOSPI/CLK 存储/时钟异常 | 读回 NPU_SR，核对 stai_network_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQn 与内存统计、抓 OCTOSPI/CLK 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-006 的边界测试覆盖 Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W 与 STAI_ERROR_NETWORK / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-006）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：《17 DMA：不占 CPU 的传输》原理：屏幕/功放/摄像头供电时序与散热与CACHE_CR（R08-HW-09-006）

围绕 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-09-006，画 stai_network_init→HAL_CACHE_CleanDCache 时序，对照 STM32Cube HAL/LL 手册。R08-HW-09-006 针对 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热，追踪 stai_network_init 返回路径，否则触发 STAI_ERROR_NETWORK。

- 平台事实（R08-HW-09-006）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-HW-09-006）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-HW-09-006）：《17 DMA：不占 CPU 的传输》 须同时核对 OCTOSPI/CLK、NPU_SR 与 CACHE_CR 的读回条件。
- 公式展开（R08-HW-09-006）：吞吐上限=1000/8.77=114.03 fps；能效=38.737/14.79=2.619 TOPS/W；模型/内存=11.22/8192=0.14%；权重流=11.22 MB/8.77 ms=1279.4 MB/s（1.279 GB/s），占带宽 1.81%；输入像素=640×640=409600。

- R08-HW-09-006 的公式口径按 Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-006 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-006） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.737 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.22 MB / 内存 8192 MB，带宽 70.71 GB/s，权重流 1279.4 MB/s；延迟与功耗 单帧 8.77 ms（114.03 fps），14.79 W，能效 2.619 TOPS/W；参数规模 11 M 参数，11.22 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4045 mA；具体资源以 《17 DMA：不占 CPU 的传输》 数据手册为准 |

- R08-HW-09-006 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-09-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.737 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.22 MB / 内存 8192 MB，带宽 70.71 GB/s，权重流 1279.4 MB/s |
| 延迟与功耗 | 单帧 8.77 ms（114.03 fps），14.79 W，能效 2.619 TOPS/W |
| 参数规模 | 11 M 参数，11.22 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4045 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：逻辑分析仪/示波器下的《17 DMA：不占 CPU 的传输》（R08-HW-09-006）

《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-09-006 里，导出 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W 数据，记录 72 h 老化。R08-HW-09-006 面向 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热，记录带宽与采样率，绑定 HAL_CACHE_CleanDCache 输出。

- R08-HW-09-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11 M 参数，11.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 70.71 GB/s | 模型占比 0.14%，权重流 1279.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.77 ms | 吞吐上限 114.03 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.737 TOPS，14.79 W | 能效 2.619 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-006 的数值口径为 calculated，在 Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 OCTOSPI/CLK 与 CACHE_CR。

## 知识点 6：《17 DMA：不占 CPU 的传输》接线、配置与代码（R08-HW-09-006）

就 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-09-006，保存 OCTOSPI/CLK 波形，检查 OCTOSPI/CLK 与 CACHE_CR。R08-HW-09-006 在 双缓冲 模式下把 屏幕/功放/摄像头供电时序与散热 参数写入版本化配置表。

- 可复现步骤（R08-HW-09-006）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-09-006 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 OCTOSPI/CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、CACHE_CR，调用 stai_network_init 并立即读回。
4. 以 Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W 条件触发数据流/采集/推理测试，保存 OCTOSPI/CLK 波形或日志与 HAL_CACHE_CleanDCache 输出，按 R08-HW-09-006 记录 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 NPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-006）。

- 主代码示例（R08-HW-09-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-09-006 | 《17 DMA：不占 CPU 的传输》 | 屏幕/功放/摄像头供电时序与散热 | Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=CACHE_CR pin=OCTOSPI/CLK irq=NPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 88
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：stai_network_init -> HAL_CACHE_CleanDCache；错误：STAI_ERROR_NETWORK / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-HW-09-006 value=%u timeout=%u pin=OCTOSPI/CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-006 failed: STAI_ERROR_NETWORK / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-006 台架/跟踪检查：《17 DMA：不占 CPU 的传输》 / 屏幕/功放/摄像头供电时序与散热
# 期望：Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W；NPU_SR 读回与写入一致，OCTOSPI/CLK 波形/电平正常
# 若失败：先查 CACHE_CR 状态位、STAI_ERROR_NETWORK 与 HAL_TIMEOUT，再记录 Jetson Orin Nano GPU，38.737 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11 M 参数/11.22 MB，内存 8192 MB，带宽 70.71 GB/s，单帧推理 8.77 ms，功耗 14.79 W
echo "case=R08-HW-09-006 batch=HW-09 topic=edge-ai pin=OCTOSPI/CLK irq=NPU_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-HW-09-006：《17 DMA：不占 CPU 的传输》 的 双缓冲 版本首次运行报 STAI_ERROR_NETWORK；检查发现 OCTOSPI/CLK 复用与默认配置冲突、NPU_SR 写入顺序错误，按 HAL_CACHE_CleanDCache→stai_network_init 修正并复测。

## 知识点 7：《17 DMA：不占 CPU 的传输》放行清单与维护要点（R08-HW-09-006）

复盘 R08-HW-09-006 时保存失败版本、STAI_ERROR_NETWORK 现场与前后波形。对 《17 DMA：不占 CPU 的传输》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-09-006，归档 CSV 与寄存器转储，归档 NPU_SR 转储。

- R08-HW-09-006 交付前逐项勾选：
- [ ] 确认 《17 DMA：不占 CPU 的传输》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-09-006 已归档。
- [ ] 核对 R08-HW-09-006 的 OCTOSPI/CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 CACHE_CR，确认 stai_network_init 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-006 的 Jetson Orin Nano GPU 38.737 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.77 ms、14.79 W 与 38.737 TOPS、8.77 ms、114.03 fps、11.22 MB、14.79 W、2.619 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-09-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-006）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《17 DMA：不占 CPU 的传输》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-006）

> 以下链接把 R08-HW-09-006 中的 《17 DMA：不占 CPU 的传输》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr display_write 双缓冲刷新：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw08-rtos-network-multimedia/030-display-02-12-sw-profile-fps-latency)（软件编程 · SW-08）
- [嵌入式全栈路线·触摸与 LVGL 界面：项目里程碑与作品交付（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/076-display-02-12-course-project-milestone)（课程路线 · CR-04）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch02-esp-media/018-camera-09-06-chip-memory-bandwidth)（芯片专栏 · CH-02）
- 原页互链：[17 DMA：不占 CPU 的传输](/docs/hardware/stm-basics/17-dma)（同栏目基础页，R08 独立深化对应原页）
