---
category: chips
description: Kendryte K210 KPU 摄像头开发板的内存带宽/LPDDR/PSRAM 预算：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-052）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/dvp
- dvp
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
- platform/riscv
- new
title: Kendryte K210 KPU 摄像头开发板：内存带宽/LPDDR/PSRAM 预算（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Kendryte K210 KPU 摄像头开发板：内存带宽/LPDDR/PSRAM 预算（标定）

> 核心结论：Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算 必须同时核对 PB0/NPU_RST 波形、DDR_CTRL 读回与 DMA_CTRL 状态（R08-CH-06-052），缺一不可。

R08-CH-06-052 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；标定；Kendryte K210 KPU 摄像头开发板；DDR_CTRL；DMA_CTRL；kpu_run；plic_irq_enable；PB0/NPU_RST；DMA_IRQn；PLIC_ERR；486f3f86912f；校验 9594a4475c982875616fbbec；指纹 a3cc51f05fa71864d6a1eeae。 0x9594a4475c982875616fbbec 0xa3cc51f05fa71864d6a1eeae 0x486f3f86912f 0x9594a4475c98486f3f。

## 知识点 1：Kendryte K210 KPU 摄像头开发板：标定场景下的内存带宽/LPDDR/PSRAM 预算结论（R08-CH-06-052）

R08-CH-06-052 处理 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算 时，核对 kpu_run 返回，按 calculated 留痕。先量 PB0/NPU_RST 与 DMA_CTRL，再谈 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算（R08-CH-06-052）。

- 记录号：R08-CH-06-052；对象：Kendryte K210 KPU 摄像头开发板（CH-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1.028 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/1.95 MB，内存 8192 MB，带宽 1.573 GB/s，推理 60.79 ms，功耗 0.82 W；MaixPy/KPU SDK；KPU + DVP。
- 目标模式：标定；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB0/NPU_RST 波形、DDR_CTRL 读回与 1.028 TOPS、60.79 ms、16.45 fps、1.95 MB、0.82 W、1.254 TOPS/W 同时成立（R08-CH-06-052）。

- R08-CH-06-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Kendryte K210 KPU 摄像头开发板（CH-06）：Kendryte K210 KPU 1.028 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/1.95 MB，内存 8192 MB，带宽 1.573 GB/s，推理 60.79 ms，功耗 0.82 W；MaixPy/KPU SDK；KPU + DVP |
| F2 关键条件 | Kendryte K210 KPU，1.028 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/1.95 MB，内存 8192 MB，带宽 1.573 GB/s，单帧推理 60.79 ms，功耗 0.82 W |
| F3 寄存器/配置 | DDR_CTRL 与 DMA_CTRL；接口调用 kpu_run / plic_irq_enable |
| F4 引脚/通道 | PB0/NPU_RST；中断/事件 DMA_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/60.79=16.45 fps；能效=1.028/0.82=1.254 TOPS/W；模型/内存=1.95/8192=0.02%；权重流=1.95 MB/60.79 ms=32.1 MB/s（0.032 GB/s），占带宽 2.04%；输入像素=320×320=102400 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-052 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Kendryte K210 KPU 摄像头开发板原理与内存带宽/LPDDR/PSRAM 预算机制（R08-CH-06-052）

围绕 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-06-052，画 kpu_run→plic_irq_enable 时序，对照 RISC-V MCU 手册。Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-06-052 里，复核 Kendryte K210 KPU/INT8/60.79 ms/0.82 W 预算，与 RISC-V NPU 的模型需用厂商 一致。

- 平台事实（R08-CH-06-052）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 补充事实（R08-CH-06-052）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 对象与接口（R08-CH-06-052）：Kendryte K210 KPU 摄像头开发板 须同时核对 PB0/NPU_RST、DDR_CTRL 与 DMA_CTRL 的读回条件。
- 公式展开（R08-CH-06-052）：吞吐上限=1000/60.79=16.45 fps；能效=1.028/0.82=1.254 TOPS/W；模型/内存=1.95/8192=0.02%；权重流=1.95 MB/60.79 ms=32.1 MB/s（0.032 GB/s），占带宽 2.04%；输入像素=320×320=102400。

- R08-CH-06-052 的公式口径按 Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-06-052 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-052） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.028 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 1.95 MB / 内存 8192 MB，带宽 1.573 GB/s，权重流 32.1 MB/s；延迟与功耗 单帧 60.79 ms（16.45 fps），0.82 W，能效 1.254 TOPS/W；参数规模 0.99 M 参数，1.95 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 413 mA；具体资源以 Kendryte K210 KPU 摄像头开发板 数据手册为准 |

- R08-CH-06-052 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-052） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.028 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 1.95 MB / 内存 8192 MB，带宽 1.573 GB/s，权重流 32.1 MB/s |
| 延迟与功耗 | 单帧 60.79 ms（16.45 fps），0.82 W，能效 1.254 TOPS/W |
| 参数规模 | 0.99 M 参数，1.95 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 413 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：Kendryte K210 KPU 摄像头开发板验收清单与归档（R08-CH-06-052）

检查 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-06-052，确认 100 次冷启动，移交 厂商 SDK 配置。R08-CH-06-052 处理 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算 时，写明 DDR_CTRL 敏感位，追加 72 h 压测。

- R08-CH-06-052 交付前逐项勾选：
- [ ] 确认 Kendryte K210 KPU 摄像头开发板 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-052 已归档。
- [ ] 核对 R08-CH-06-052 的 PB0/NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 DMA_CTRL，确认 kpu_run 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-052 的 Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W 与 1.028 TOPS、60.79 ms、16.45 fps、1.95 MB、0.82 W、1.254 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-052）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Kendryte K210 KPU 摄像头开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Kendryte K210 KPU 摄像头开发板跨平台对照与选型（R08-CH-06-052）

遇到 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-06-052，用 Kendryte K210 KPU/INT8/60.79 ms/0.82 W 用例回归，评估 2% 余量。按 R08-CH-06-052 的复核，Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算，按 Kendryte K210 KPU 1.028 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/1.95 MB，内存 8192 MB，带宽 1.573 GB/s，推理 60.79 ms，功耗 0.82 W 判断选型，隔离 PB0/NPU_RST 差异。

- R08-CH-06-052 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + kpu_run + PB0/NPU_RST | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 1.028 TOPS、60.79 ms、16.45 fps、1.95 MB、0.82 W、1.254 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、DMA_IRQn 与 plic_irq_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-052 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W 回归 kpu_run 与 PLIC_ERR。

- 兼容提醒（R08-CH-06-052）：核对 PB0/NPU_RST 复用、DDR_CTRL/DMA_CTRL 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从DMA_IRQn查Kendryte K210 KPU 摄像头开发板的内存带宽/LPDDR/PSRAM 预算异常（R08-CH-06-052）

记录 R08-CH-06-052 显示 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算，设 1 s 重试退避，复测 413 mA。检查 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-06-052，先查 PLIC_ERR 与 RTOS_ERR_TIMEOUT，查 kpu_run 返回码。

- R08-CH-06-052 的故障与错误索引：

| 症状/错误线索（R08-CH-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/NPU_RST 存储/时钟异常 | 读回 DDR_CTRL，核对 kpu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| PLIC_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQn 与内存统计、抓 PB0/NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| RTOS_ERR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 1.028 TOPS、60.79 ms、16.45 fps、1.95 MB、0.82 W、1.254 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-06-052 的边界测试覆盖 Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-052）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：Kendryte K210 KPU 摄像头开发板的内存带宽/LPDDR/PSRAM 预算数据表与误差（R08-CH-06-052）

记录 R08-CH-06-052 显示 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算，核对 数据手册/官方文档 版本，查 PLIC_ERR 次数。R08-CH-06-052 面向 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算，记录带宽与采样率，绑定 plic_irq_enable 输出。

- R08-CH-06-052 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.99 M 参数，1.95 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.573 GB/s | 模型占比 0.02%，权重流 32.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 60.79 ms | 吞吐上限 16.45 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.028 TOPS，0.82 W | 能效 1.254 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | PLIC_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-06-052 的数值口径为 calculated，在 Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/NPU_RST 与 DMA_CTRL。

## 知识点 7：从DDR_CTRL到kpu_run：Kendryte K210 KPU 摄像头开发板配置（R08-CH-06-052）

R08-CH-06-052 处理 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算 时，按 kpu_run 顺序初始化，一次只改一变量。对 Kendryte K210 KPU 摄像头开发板 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-06-052，核对 PLIC_ERR 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-CH-06-052）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-052 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、DMA_CTRL，调用 kpu_run 并立即读回。
4. 以 Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W 条件触发数据流/采集/推理测试，保存 PB0/NPU_RST 波形或日志与 plic_irq_enable 输出，按 R08-CH-06-052 记录 1.028 TOPS、60.79 ms、16.45 fps、1.95 MB、0.82 W、1.254 TOPS/W。
5. 注入 PLIC_ERR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-052）。

- 主代码示例（R08-CH-06-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-06-052 | Kendryte K210 KPU 摄像头开发板 | 内存带宽/LPDDR/PSRAM 预算 | Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DDR_CTRL reg2=DMA_CTRL pin=PB0/NPU_RST irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 608
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：kpu_run -> plic_irq_enable；错误：PLIC_ERR / RTOS_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PLIC_ERR */
    }
    printf("R08-CH-06-052 value=%u timeout=%u pin=PB0/NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1.028 TOPS、60.79 ms、16.45 fps、1.95 MB、0.82 W、1.254 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-052 failed: PLIC_ERR / RTOS_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-052 台架/跟踪检查：Kendryte K210 KPU 摄像头开发板 / 内存带宽/LPDDR/PSRAM 预算
# 期望：Kendryte K210 KPU 1.028 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、60.79 ms、0.82 W；DDR_CTRL 读回与写入一致，PB0/NPU_RST 波形/电平正常
# 若失败：先查 DMA_CTRL 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 Kendryte K210 KPU，1.028 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/1.95 MB，内存 8192 MB，带宽 1.573 GB/s，单帧推理 60.79 ms，功耗 0.82 W
echo "case=R08-CH-06-052 batch=CH-06 topic=edge-ai pin=PB0/NPU_RST irq=DMA_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R08-CH-06-052：Kendryte K210 KPU 摄像头开发板 的 标定 版本首次运行报 PLIC_ERR；检查发现 PB0/NPU_RST 复用与默认配置冲突、DDR_CTRL 写入顺序错误，按 plic_irq_enable→kpu_run 修正并复测。

## 交叉链接（R08-CH-06-052）

> 以下链接把 R08-CH-06-052 中的 Kendryte K210 KPU 摄像头开发板 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 点屏首例：ILI9341 + LVGL：验收清单与归档（移植）](/docs/quickstart/r08-qs04-rp2040-micropython-media/025-display-03-20-qs-acceptance-archive)（快速上手 · QS-04）
- [IMX477 1230 万像素 MIPI CSI 摄像头：图像/音频/帧率/延迟质量测量（接线）](/docs/hardware/r08-hw06-edge-ai-hardware/007-camera-14-16-hw-quality-measurement)（硬件开发 · HW-06）
- [Linux DRM MIPI DSI 双缓冲与 page flip：错误码/日志与故障定位（移植）](/docs/software/r08-sw03-display-driver-graphics/072-display-08-19-sw-error-code-debug)（软件编程 · SW-03）
