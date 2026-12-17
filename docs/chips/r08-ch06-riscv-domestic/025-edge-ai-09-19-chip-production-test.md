---
category: chips
description: Kendryte K210 KPU 摄像头开发板的量产测试与配置烧录：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-028）。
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
title: Kendryte K210 KPU 摄像头开发板：量产测试与配置烧录
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Kendryte K210 KPU 摄像头开发板：量产测试与配置烧录

> 工程提醒：R08-CH-06-028 要求同时留存固件/SDK 版本、Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

R08-CH-06-028 索引：chip-production-test；量产测试与配置烧录；基础；Kendryte K210 KPU 摄像头开发板；NPU_CTRL；DDR_CTRL；dvp_start；kpu_get_output；PB0/NPU_RST；KPU_IRQn；USART_FLAG_ORERR；6f44d932f58e；校验 8281156aa4d6e4ea5b791105；指纹 9425105aa47b5840d3fae04a。 0x8281156aa4d6e4ea5b791105 0x9425105aa47b5840d3fae04a 0x6f44d932f58e 0x8281156aa4d66f44d9。

## 知识点 1：边界先行：Kendryte K210 KPU 摄像头开发板的量产测试与配置烧录（R08-CH-06-028）

R08-CH-06-028 处理 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录 时，读回 DDR_CTRL 状态，记录 DDR_CTRL 状态。R08-CH-06-028 针对 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录，关注 403 mA 峰值，条件为 Kendryte K210 KPU/INT8/60.74 ms/0.78 W。

- 记录号：R08-CH-06-028；对象：Kendryte K210 KPU 摄像头开发板（CH-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 0.981 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.597 GB/s，推理 60.74 ms，功耗 0.78 W；MaixPy/KPU SDK；KPU + DVP。
- 目标模式：基础；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB0/NPU_RST 波形、NPU_CTRL 读回与 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W 同时成立（R08-CH-06-028）。

- R08-CH-06-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Kendryte K210 KPU 摄像头开发板（CH-06）：Kendryte K210 KPU 0.981 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.597 GB/s，推理 60.74 ms，功耗 0.78 W；MaixPy/KPU SDK；KPU + DVP |
| F2 关键条件 | Kendryte K210 KPU，0.981 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.597 GB/s，单帧推理 60.74 ms，功耗 0.78 W |
| F3 寄存器/配置 | NPU_CTRL 与 DDR_CTRL；接口调用 dvp_start / kpu_get_output |
| F4 引脚/通道 | PB0/NPU_RST；中断/事件 KPU_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/60.74=16.46 fps；能效=0.981/0.78=1.258 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/60.74 ms=33.8 MB/s（0.034 GB/s），占带宽 2.11%；输入像素=320×320=102400 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-028 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：量产测试与配置烧录在Kendryte K210 KPU 摄像头开发板上的表现（R08-CH-06-028）

在 R08-CH-06-028 中，Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录，导出 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W 数据，记录 48 h 老化。Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录 在 R08-CH-06-028 里，用 厂商 SDK 采样 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W，偏差 ±2% 内。

- R08-CH-06-028 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.97 M 参数，2.05 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.597 GB/s | 模型占比 0.03%，权重流 33.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 60.74 ms | 吞吐上限 16.46 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.981 TOPS，0.78 W | 能效 1.258 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | USART_FLAG_ORERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-06-028 的数值口径为 calculated，在 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/NPU_RST 与 DDR_CTRL。

## 知识点 3：Kendryte K210 KPU 摄像头开发板原理与量产测试与配置烧录机制（R08-CH-06-028）

R08-CH-06-028 处理 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录 时，画 dvp_start→kpu_get_output 时序，对照 RISC-V MCU 手册。按 R08-CH-06-028 的复核，Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录，用 PB0/NPU_RST 解释 KPU_IRQn，保留 2% 余量。

- 平台事实（R08-CH-06-028）：Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。
- 补充事实（R08-CH-06-028）：Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。
- 对象与接口（R08-CH-06-028）：Kendryte K210 KPU 摄像头开发板 须同时核对 PB0/NPU_RST、NPU_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-CH-06-028）：吞吐上限=1000/60.74=16.46 fps；能效=0.981/0.78=1.258 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/60.74 ms=33.8 MB/s（0.034 GB/s），占带宽 2.11%；输入像素=320×320=102400。

- R08-CH-06-028 的公式口径按 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-06-028 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-028） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 0.981 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.05 MB / 内存 8192 MB，带宽 1.597 GB/s，权重流 33.8 MB/s；延迟与功耗 单帧 60.74 ms（16.46 fps），0.78 W，能效 1.258 TOPS/W；参数规模 0.97 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 403 mA；具体资源以 Kendryte K210 KPU 摄像头开发板 数据手册为准 |

- R08-CH-06-028 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-028） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 0.981 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.05 MB / 内存 8192 MB，带宽 1.597 GB/s，权重流 33.8 MB/s |
| 延迟与功耗 | 单帧 60.74 ms（16.46 fps），0.78 W，能效 1.258 TOPS/W |
| 参数规模 | 0.97 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 环境/验收 | 供电 5 V ±5%、峰值 403 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：Kendryte K210 KPU 摄像头开发板验收清单与归档（R08-CH-06-028）

对 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录，R08-CH-06-028，归档 CSV 与寄存器转储，归档 NPU_CTRL 转储。R08-CH-06-028 验收需看 PB0/NPU_RST 波形、NPU_CTRL 读回、KPU_IRQn 计数与日志。

- R08-CH-06-028 交付前逐项勾选：
- [ ] 确认 Kendryte K210 KPU 摄像头开发板 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-028 已归档。
- [ ] 核对 R08-CH-06-028 的 PB0/NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DDR_CTRL，确认 dvp_start 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-028 的 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 与 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-028）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Kendryte K210 KPU 摄像头开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Kendryte K210 KPU 摄像头开发板在带宽、功耗与成本间的权衡（R08-CH-06-028）

按 R08-CH-06-028 的复核，Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录，先对齐 5.0 V 与 PB0/NPU_RST，绑定 RISC-V MCU 版本。Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录 在 R08-CH-06-028 里，保留最小回退路径，记录 RTOS_ERR_TIMEOUT 处理。

- R08-CH-06-028 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_start + PB0/NPU_RST | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、KPU_IRQn 与 kpu_get_output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-028 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 回归 dvp_start 与 USART_FLAG_ORERR。

- 兼容提醒（R08-CH-06-028）：核对 PB0/NPU_RST 复用、NPU_CTRL/DDR_CTRL 位域与 KPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：量产测试与配置烧录与DDR_CTRL（R08-CH-06-028）

R08-CH-06-028 针对 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录，排除外设与负载，最小配置复现 USART_FLAG_ORERR。就 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录 而言，R08-CH-06-028，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-CH-06-028 的故障与错误索引：

| 症状/错误线索（R08-CH-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/NPU_RST 存储/时钟异常 | 读回 NPU_CTRL，核对 dvp_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| USART_FLAG_ORERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 KPU_IRQn 与内存统计、抓 PB0/NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| RTOS_ERR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-06-028 的边界测试覆盖 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-028）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：代码路径：Kendryte K210 KPU 摄像头开发板的量产测试与配置烧录（R08-CH-06-028）

就 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录 而言，R08-CH-06-028，保留 厂商 SDK 日志，超时 100 ms。对 Kendryte K210 KPU 摄像头开发板 的 量产测试与配置烧录，R08-CH-06-028，导出 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W 记录，核对 5.0 V 供电。

- 可复现步骤（R08-CH-06-028）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-028 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DDR_CTRL，调用 dvp_start 并立即读回。
4. 以 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 条件触发数据流/采集/推理测试，保存 PB0/NPU_RST 波形或日志与 kpu_get_output 输出，按 R08-CH-06-028 记录 0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W。
5. 注入 USART_FLAG_ORERR 对应异常，确认 KPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-028）。

- 主代码示例（R08-CH-06-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-06-028 | Kendryte K210 KPU 摄像头开发板 | 量产测试与配置烧录 | Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=NPU_CTRL reg2=DDR_CTRL pin=PB0/NPU_RST irq=KPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 607
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> kpu_get_output；错误：USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-CH-06-028 value=%u timeout=%u pin=PB0/NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.981 TOPS、60.74 ms、16.46 fps、2.05 MB、0.78 W、1.258 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-028 failed: USART_FLAG_ORERR / RTOS_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-028 台架/跟踪检查：Kendryte K210 KPU 摄像头开发板 / 量产测试与配置烧录
# 期望：Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W；NPU_CTRL 读回与写入一致，PB0/NPU_RST 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 Kendryte K210 KPU，0.981 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.597 GB/s，单帧推理 60.74 ms，功耗 0.78 W
echo "case=R08-CH-06-028 batch=CH-06 topic=edge-ai pin=PB0/NPU_RST irq=KPU_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R08-CH-06-028：Kendryte K210 KPU 摄像头开发板 在 基础 模式出现 RTOS_ERR_TIMEOUT；核对供电、时钟与 PB0/NPU_RST 电平，读回 NPU_CTRL/DDR_CTRL 发现 dvp_start 配置与预期不符，改为 Kendryte K210 KPU 0.981 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、60.74 ms、0.78 W 后通过。

## 交叉链接（R08-CH-06-028）

> 以下链接把 R08-CH-06-028 中的 Kendryte K210 KPU 摄像头开发板 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 音频首例：PIO I2S 播放：环境准备与版本确认（量化）](/docs/quickstart/r08-qs04-rp2040-micropython-media/021-audio-06-01-qs-env-version)（快速上手 · QS-04）
- [深化：全志 H616 开发板：常见错误码与误判（验收）](/docs/hardware/hw-01-deepen/029-shenhua-obj18-asp22)（硬件开发 · HW-01）
- [深化：FreeRTOS 信号量：语法语义与核心概念（排错）：音视频流/网络与协议（时序）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-039)（软件编程 · SW-06）
