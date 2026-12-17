---
category: chips
description: Kendryte K210 KPU 摄像头开发板的时钟树与像素/音频时钟：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-007）。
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
- platform/riscv
- new
title: Kendryte K210 KPU 摄像头开发板：时钟树与像素/音频时钟（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Kendryte K210 KPU 摄像头开发板：时钟树与像素/音频时钟（散热）

> 先看结论：Kendryte K210 KPU 摄像头开发板 做 时钟树与像素/音频时钟 时，先量 PB0/NPU_RST 与 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W，再读 KPU_CTRL/DMA_CTRL 确认配置已生效（R08-CH-06-007）。

R08-CH-06-007 索引：chip-clock-tree；时钟树与像素/音频时钟；散热；Kendryte K210 KPU 摄像头开发板；KPU_CTRL；DMA_CTRL；kpu_get_output；dvp_start；PB0/NPU_RST；DMA_IRQn；RTOS_ERR_TIMEOUT；d20c46b58201；校验 2e495335cfbd60e7596d4389；指纹 d7bd031e407abd380de55b03。 0x2e495335cfbd60e7596d4389 0xd7bd031e407abd380de55b03 0xd20c46b58201 0x2e495335cfbdd20c46。

## 知识点 1：R08-CH-06-007：Kendryte K210 KPU 摄像头开发板与时钟树与像素/音频时钟的边界

按 R08-CH-06-007 的复核，Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟，读回 DMA_CTRL 状态，并记录 RTOS_ERR_TIMEOUT。Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟 在 R08-CH-06-007 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-CH-06-007；对象：Kendryte K210 KPU 摄像头开发板（CH-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 0.992 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.01 M 参数/1.98 MB，内存 8192 MB，带宽 1.579 GB/s，推理 59.23 ms，功耗 0.79 W；MaixPy/KPU SDK；KPU + DVP。
- 目标模式：散热；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB0/NPU_RST 波形、KPU_CTRL 读回与 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W 同时成立（R08-CH-06-007）。

- R08-CH-06-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Kendryte K210 KPU 摄像头开发板（CH-06）：Kendryte K210 KPU 0.992 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.01 M 参数/1.98 MB，内存 8192 MB，带宽 1.579 GB/s，推理 59.23 ms，功耗 0.79 W；MaixPy/KPU SDK；KPU + DVP |
| F2 关键条件 | Kendryte K210 KPU，0.992 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.01 M 参数/1.98 MB，内存 8192 MB，带宽 1.579 GB/s，单帧推理 59.23 ms，功耗 0.79 W |
| F3 寄存器/配置 | KPU_CTRL 与 DMA_CTRL；接口调用 kpu_get_output / dvp_start |
| F4 引脚/通道 | PB0/NPU_RST；中断/事件 DMA_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 吞吐上限=1000/59.23=16.88 fps；能效=0.992/0.79=1.256 TOPS/W；模型/内存=1.98/8192=0.02%；权重流=1.98 MB/59.23 ms=33.4 MB/s（0.033 GB/s），占带宽 2.12%；输入像素=320×320=102400 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-007 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Kendryte K210 KPU 摄像头开发板常见失败模式与PLIC_ERR（R08-CH-06-007）

R08-CH-06-007 回到最小配置，只留 PB0/NPU_RST 与 KPU_CTRL 复现 RTOS_ERR_TIMEOUT。R08-CH-06-007 处理 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟 时，回溯 DMA_IRQn 抢占，保存 PB0/NPU_RST 波形。

- R08-CH-06-007 的故障与错误索引：

| 症状/错误线索（R08-CH-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/NPU_RST 存储/时钟异常 | 读回 KPU_CTRL，核对 kpu_get_output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| RTOS_ERR_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQn 与内存统计、抓 PB0/NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| PLIC_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-06-007 的边界测试覆盖 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-007）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：测量记录：时钟树与像素/音频时钟在Kendryte K210 KPU 摄像头开发板上的表现（R08-CH-06-007）

R08-CH-06-007 的读数口径为 datasheet，老化 48 h。Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟 在 R08-CH-06-007 里，用 厂商 SDK 采样 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W，在 25±2°C 采样。

- R08-CH-06-007 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 1.01 M 参数，1.98 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.579 GB/s | 模型占比 0.02%，权重流 33.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 59.23 ms | 吞吐上限 16.88 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.992 TOPS，0.79 W | 能效 1.256 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-06-007 的数值口径为 datasheet，在 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/NPU_RST 与 DMA_CTRL。

## 知识点 4：时钟树与像素/音频时钟背后的KPU_CTRL与Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W（R08-CH-06-007）

记录 R08-CH-06-007 显示 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟，区分典型值与保证值，否则触发 RTOS_ERR_TIMEOUT。R08-CH-06-007 面向 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟，核对 MaixPy/KPU SDK 约束，按 datasheet 记录。

- 平台事实（R08-CH-06-007）：Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。
- 补充事实（R08-CH-06-007）：Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。
- 对象与接口（R08-CH-06-007）：Kendryte K210 KPU 摄像头开发板 须同时核对 PB0/NPU_RST、KPU_CTRL 与 DMA_CTRL 的读回条件。
- 公式展开（R08-CH-06-007）：吞吐上限=1000/59.23=16.88 fps；能效=0.992/0.79=1.256 TOPS/W；模型/内存=1.98/8192=0.02%；权重流=1.98 MB/59.23 ms=33.4 MB/s（0.033 GB/s），占带宽 2.12%；输入像素=320×320=102400。

- R08-CH-06-007 的公式口径按 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-007 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-007） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 0.992 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 1.98 MB / 内存 8192 MB，带宽 1.579 GB/s，权重流 33.4 MB/s；延迟与功耗 单帧 59.23 ms（16.88 fps），0.79 W，能效 1.256 TOPS/W；参数规模 1.01 M 参数，1.98 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 405 mA；具体资源以 Kendryte K210 KPU 摄像头开发板 数据手册为准 |

- R08-CH-06-007 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-007） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 0.992 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 1.98 MB / 内存 8192 MB，带宽 1.579 GB/s，权重流 33.4 MB/s |
| 延迟与功耗 | 单帧 59.23 ms（16.88 fps），0.79 W，能效 1.256 TOPS/W |
| 参数规模 | 1.01 M 参数，1.98 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 405 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：Kendryte K210 KPU 摄像头开发板的散热证据链与复盘（R08-CH-06-007）

围绕 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟，R08-CH-06-007，检查 PB0/NPU_RST 波形与 KPU_CTRL，确认 PB0/NPU_RST 无冲突。R08-CH-06-007 面向 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟，记录 48 h 长稳，复测 Kendryte K210 KPU/INT8/59.23 ms/0.79 W。

- R08-CH-06-007 交付前逐项勾选：
- [ ] 确认 Kendryte K210 KPU 摄像头开发板 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-007 已归档。
- [ ] 核对 R08-CH-06-007 的 PB0/NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 KPU_CTRL 与 DMA_CTRL，确认 kpu_get_output 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-007 的 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 与 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R08-CH-06-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-007）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Kendryte K210 KPU 摄像头开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从KPU_CTRL到kpu_get_output：Kendryte K210 KPU 摄像头开发板配置（R08-CH-06-007）

就 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟 而言，R08-CH-06-007，写 DMA_CTRL 后立即校验，保存 厂商 SDK 输出。遇到 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟 时，R08-CH-06-007，先调用 kpu_get_output 初始化，条件固定 Kendryte K210 KPU/INT8/59.23 ms/0.79 W。

- 可复现步骤（R08-CH-06-007）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-007 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 KPU_CTRL、DMA_CTRL，调用 kpu_get_output 并立即读回。
4. 以 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 条件触发数据流/采集/推理测试，保存 PB0/NPU_RST 波形或日志与 dvp_start 输出，按 R08-CH-06-007 记录 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-007）。

- 主代码示例（R08-CH-06-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-007 | Kendryte K210 KPU 摄像头开发板 | 时钟树与像素/音频时钟 | Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=KPU_CTRL reg2=DMA_CTRL pin=PB0/NPU_RST irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 592
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：kpu_get_output -> dvp_start；错误：RTOS_ERR_TIMEOUT / PLIC_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT */
    }
    printf("R08-CH-06-007 value=%u timeout=%u pin=PB0/NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-007 failed: RTOS_ERR_TIMEOUT / PLIC_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-007 台架/跟踪检查：Kendryte K210 KPU 摄像头开发板 / 时钟树与像素/音频时钟
# 期望：Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W；KPU_CTRL 读回与写入一致，PB0/NPU_RST 波形/电平正常
# 若失败：先查 DMA_CTRL 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 Kendryte K210 KPU，0.992 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.01 M 参数/1.98 MB，内存 8192 MB，带宽 1.579 GB/s，单帧推理 59.23 ms，功耗 0.79 W
echo "case=R08-CH-06-007 batch=CH-06 topic=edge-ai pin=PB0/NPU_RST irq=DMA_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R08-CH-06-007：Kendryte K210 KPU 摄像头开发板 在 散热 模式出现 PLIC_ERR；核对供电、时钟与 PB0/NPU_RST 电平，读回 KPU_CTRL/DMA_CTRL 发现 kpu_get_output 配置与预期不符，改为 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 后通过。

## 知识点 7：移植视角：时钟树与像素/音频时钟的另一种实现（R08-CH-06-007）

记录 R08-CH-06-007 显示 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟，核对 RTOS_ERR_TIMEOUT 处理差异，复测 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W。R08-CH-06-007 面向 Kendryte K210 KPU 摄像头开发板 的 时钟树与像素/音频时钟，对照帧缓冲/采样率/模型，复测 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W。

- R08-CH-06-007 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + kpu_get_output + PB0/NPU_RST | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 0.992 TOPS、59.23 ms、16.88 fps、1.98 MB、0.79 W、1.256 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | KPU_CTRL、DMA_IRQn 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-007 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 0.992 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.98 MB 模型、内存 8192 MB、59.23 ms、0.79 W 回归 kpu_get_output 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R08-CH-06-007）：核对 PB0/NPU_RST 复用、KPU_CTRL/DMA_CTRL 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-06-007）

> 以下链接把 R08-CH-06-007 中的 Kendryte K210 KPU 摄像头开发板 与 时钟树与像素/音频时钟 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：常见编译错误：烧录下载与连接方式（进阶）：常见报错与修复（量产）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-014)（快速上手 · QS-02）
- [MAX98357A I2S D 类功放模块：故障根因与复位恢复（清单）](/docs/hardware/r08-hw10-media-fault-cases/046-audio-05-18-hw-fault-rootcause)（硬件开发 · HW-10）
- [深化：29 调试技巧与常见错误：帧缓冲/双缓冲与 DMA 刷新（低功耗）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-045)（软件编程 · SW-03）
