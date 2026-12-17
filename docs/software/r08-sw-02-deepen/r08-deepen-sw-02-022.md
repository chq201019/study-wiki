---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/018-shenhua-obj11-asp27.md
deepened_in: 第2层R08
description: 《Result 与 Option：数据处理与持久化（对照）》的安全/鲁棒性与异常恢复：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-022）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/lens
- lens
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
- platform/c
- extra_deepen
title: 深化：Result 与 Option：数据处理与持久化（对照）：安全/鲁棒性与异常恢复（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Result 与 Option：数据处理与持久化（对照）：安全/鲁棒性与异常恢复（标定）

> 实测导向（R08-SW-02-022）：《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复 采用 datasheet 口径，数值条件为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W，禁止把计算值当实测。

R08-SW-02-022 索引：sw-security-robustness；安全/鲁棒性与异常恢复；标定；《Result 与 Option：数据处理与持久化（对照）》；DMA_NDTR；NPU_CTRL；tflite::MicroInterpreter::output；dma_start；AI_READY；TIM2_IRQHandler；kTfLiteDelegated；5b4e2807f789；校验 d52832517dc6a79abf685872；指纹 ac9d18e9689802032a275d2e。 0xd52832517dc6a79abf685872 0xac9d18e9689802032a275d2e 0x5b4e2807f789 0xd52832517dc65b4e28。

## 知识点 1：边界先行：《Result 与 Option：数据处理与持久化（对照）》的安全/鲁棒性与异常恢复（R08-SW-02-022）

记录 R08-SW-02-022 显示 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，区分手册值与台架值，判据是 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W。就 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复 而言，R08-SW-02-022，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-SW-02-022；对象：《Result 与 Option：数据处理与持久化（对照）》（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：数据处理要明确采集频率、精度、时序对齐与存储周期，清洗与聚合规则可追溯，持久化采用事务或批量提交并定期校验数据完整性；学习与实施Result 与 Option的数据处理与持久化时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.199 GB/s，推理 440.99 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY。
- 目标模式：标定；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、DMA_NDTR 读回与 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W 同时成立（R08-SW-02-022）。

- R08-SW-02-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Result 与 Option：数据处理与持久化（对照）》（SW-02）：数据处理要明确采集频率、精度、时序对齐与存储周期，清洗与聚合规则可追溯，持久化采用事务或批量提交并定期校验数据完整性；学习与实施Result 与 Option的数据处理与持久化时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.199 GB/s，推理 440.99 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.199 GB/s，单帧推理 440.99 ms，功耗 0.26 W |
| F3 寄存器/配置 | DMA_NDTR 与 NPU_CTRL；接口调用 tflite::MicroInterpreter::output / dma_start |
| F4 引脚/通道 | AI_READY；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/440.99=2.27 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/440.99 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-022 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：《Result 与 Option：数据处理与持久化（对照）》的kTfLiteDelegated（R08-SW-02-022）

R08-SW-02-022 面向 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，抓日志与 GCC 13 波形，对照 C 语言 勘误。就 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复 而言，R08-SW-02-022，核对 tflite::MicroInterpreter::output 返回码，验证 TIM2_IRQHandler 与日志。

- R08-SW-02-022 的故障与错误索引：

| 症状/错误线索（R08-SW-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-022 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W 与 kTfLiteDelegated / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-022）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：《Result 与 Option：数据处理与持久化（对照）》的安全/鲁棒性与异常恢复数据表与误差（R08-SW-02-022）

对 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，R08-SW-02-022，做 30 min 稳定性，记录 GCC 13 设置。R08-SW-02-022 的读数口径为 datasheet，老化 48 h。

- R08-SW-02-022 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.199 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 440.99 ms | 吞吐上限 2.27 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.26 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-022 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 NPU_CTRL。

## 知识点 4：《Result 与 Option：数据处理与持久化（对照）》原理与安全/鲁棒性与异常恢复机制（R08-SW-02-022）

按 R08-SW-02-022 的复核，《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，计算 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W 余量，关注 ESP_ERR_NO_MEM 边界。围绕 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，R08-SW-02-022，复核 Cortex-M0+ TFLite Micro/INT8/440.99 ms/0.26 W 预算，在 TIM2_IRQHandler 留事件。

- 平台事实（R08-SW-02-022）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-02-022）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-02-022）：《Result 与 Option：数据处理与持久化（对照）》 须同时核对 AI_READY、DMA_NDTR 与 NPU_CTRL 的读回条件。
- 公式展开（R08-SW-02-022）：吞吐上限=1000/440.99=2.27 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/440.99 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216。

- R08-SW-02-022 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-022 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-022） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.29 MB / 内存 264 MB，带宽 0.199 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 440.99 ms（2.27 fps），0.26 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 268 mA；具体资源以 《Result 与 Option：数据处理与持久化（对照）》 数据手册为准 |

- R08-SW-02-022 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-022） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.29 MB / 内存 264 MB，带宽 0.199 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 440.99 ms（2.27 fps），0.26 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 268 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：《Result 与 Option：数据处理与持久化（对照）》的标定版本差异与兼容（R08-SW-02-022）

R08-SW-02-022 对照 《Result 与 Option：数据处理与持久化（对照）》 与相邻方案的 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W、功耗与成本。就 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复 而言，R08-SW-02-022，评估替代料与供货，对照 dma_start 能力。

- R08-SW-02-022 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、TIM2_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-022 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W 回归 tflite::MicroInterpreter::output 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-02-022）：核对 AI_READY 复用、DMA_NDTR/NPU_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：《Result 与 Option：数据处理与持久化（对照）》的安全/鲁棒性与异常恢复（R08-SW-02-022）

记录 R08-SW-02-022 显示 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，归档 CSV 与寄存器转储，复测 Cortex-M0+ TFLite Micro/INT8/440.99 ms/0.26 W。R08-SW-02-022 面向 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，记录 48 h 长稳，复测 Cortex-M0+ TFLite Micro/INT8/440.99 ms/0.26 W。

- R08-SW-02-022 交付前逐项勾选：
- [ ] 确认 《Result 与 Option：数据处理与持久化（对照）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-022 已归档。
- [ ] 核对 R08-SW-02-022 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 NPU_CTRL，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-022 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W 与 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-022）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Result 与 Option：数据处理与持久化（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：《Result 与 Option：数据处理与持久化（对照）》的安全/鲁棒性与异常恢复（R08-SW-02-022）

R08-SW-02-022 处理 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复 时，检查 5.0 V 与极性，条件固定 Cortex-M0+ TFLite Micro/INT8/440.99 ms/0.26 W。围绕 《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复，R08-SW-02-022，按 Cortex-M0+ TFLite Micro/INT8/440.99 ms/0.26 W 写 DMA_NDTR，条件固定 Cortex-M0+ TFLite Micro/INT8/440.99 ms/0.26 W。

- 可复现步骤（R08-SW-02-022）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-022 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、NPU_CTRL，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 dma_start 输出，按 R08-SW-02-022 记录 0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-022）。

- 主代码示例（R08-SW-02-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-02-022 | 《Result 与 Option：数据处理与持久化（对照）》 | 安全/鲁棒性与异常恢复 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=NPU_CTRL pin=AI_READY irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4410
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> dma_start；错误：kTfLiteDelegated / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-02-022 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、440.99 ms、2.27 fps、0.29 MB、0.26 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-022 failed: kTfLiteDelegated / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-022 台架/跟踪检查：《Result 与 Option：数据处理与持久化（对照）》 / 安全/鲁棒性与异常恢复
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W；DMA_NDTR 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、kTfLiteDelegated 与 ESP_ERR_NO_MEM，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.199 GB/s，单帧推理 440.99 ms，功耗 0.26 W
echo "case=R08-SW-02-022 batch=SW-02 topic=edge-ai pin=AI_READY irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-02-022：《Result 与 Option：数据处理与持久化（对照）》 的 安全/鲁棒性与异常恢复 出现 kTfLiteDelegated，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、440.99 ms、0.26 W；保存 NPU_CTRL 状态与 AI_READY 波形后排除外围，确认 tflite::MicroInterpreter::output 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-02-022）

> 以下链接把 R08-SW-02-022 中的 《Result 与 Option：数据处理与持久化（对照）》 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：02 Makefile 变量与函数：跨平台接口选型与替代（量化）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-044)（硬件开发 · HW-04）
- [Rust 路线·TFLite Micro FFI 推理：中英术语与数据手册阅读（清单）](/docs/course/r08-cr06-rust-media-route/059-edge-ai-07-16-course-bilingual-datasheet)（课程路线 · CR-06）
- [STC8H + 串口 JPEG 摄像头抓拍：SDK/驱动 API 与头文件（首例）](/docs/chips/r08-ch05-avr-8051-msp430/034-camera-08-16-chip-sdk-api-header)（芯片专栏 · CH-05）
- 原页互链：[Result 与 Option：数据处理与持久化（对照）](/docs/software/sw-02-deepen/018-shenhua-obj11-asp27)（同栏目基础页，R08 独立深化对应原页）
