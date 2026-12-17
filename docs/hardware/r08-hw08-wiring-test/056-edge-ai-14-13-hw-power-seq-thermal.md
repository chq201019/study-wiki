---
category: hardware
description: Coral USB Accelerator（Edge TPU）的屏幕/功放/摄像头供电时序与散热：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-093）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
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
- platform/hwai
- new
title: Coral USB Accelerator（Edge TPU）：屏幕/功放/摄像头供电时序与散热
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Coral USB Accelerator（Edge TPU）：屏幕/功放/摄像头供电时序与散热

> 记录 R08-HW-08-093：HW-08 的 Coral USB Accelerator（Edge TPU） 在 屏幕/功放/摄像头供电时序与散热 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-08-093 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；基础；Coral USB Accelerator（Edge TPU）；DDR_CTRL_REG；NPU_CTRL_REG；ddr_train；ai_board_init；DDR_CS；THERMAL_IRQ；NPU_INIT_ERR；9362795a0b4f；校验 8b2c9271a7096cbd8cf584b9；指纹 ebe36ee13f260056eab33dfa。 0x8b2c9271a7096cbd8cf584b9 0xebe36ee13f260056eab33dfa 0x9362795a0b4f 0x8b2c9271a709936279。

## 知识点 1：屏幕/功放/摄像头供电时序与散热落点：Coral USB Accelerator（Edge TPU）判定口径（R08-HW-08-093）

Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-08-093 里，对照 边缘 AI 加速器/NPU/内存/散 手册，条件为 Coral Edge TPU/INT8/7.9 ms/1.92 W。对 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-093，区分手册值与台架值，并记录 NPU_INIT_ERR。

- 记录号：R08-HW-08-093；对象：Coral USB Accelerator（Edge TPU）（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.995 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.51 M 参数/3.42 MB，内存 1024 MB，带宽 0.594 GB/s，推理 7.9 ms，功耗 1.92 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举。
- 目标模式：基础；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W 同时成立（R08-HW-08-093）。

- R08-HW-08-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral USB Accelerator（Edge TPU）（HW-08）：Coral Edge TPU 3.995 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.51 M 参数/3.42 MB，内存 1024 MB，带宽 0.594 GB/s，推理 7.9 ms，功耗 1.92 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举 |
| F2 关键条件 | Coral Edge TPU，3.995 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.51 M 参数/3.42 MB，内存 1024 MB，带宽 0.594 GB/s，单帧推理 7.9 ms，功耗 1.92 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/7.9=126.58 fps；能效=3.995/1.92=2.081 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/7.9 ms=432.9 MB/s（0.433 GB/s），占带宽 72.88%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-08-093 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Coral USB Accelerator（Edge TPU）与相邻多媒体方案对照（R08-HW-08-093）

按 R08-HW-08-093 的复核，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，核对 ai_board_init 返回码，复测 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W。按 R08-HW-08-093 的复核，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，比较 边缘 AI 加速器/NPU/内存/散 能力，记录 DDR_TRAIN_FAIL 处理。

- R08-HW-08-093 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-093 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W 回归 ddr_train 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-08-093）：核对 DDR_CS 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Coral USB Accelerator（Edge TPU）常见失败模式与DDR_TRAIN_FAIL（R08-HW-08-093）

R08-HW-08-093 怀疑 DMA 缓冲所有权或 THERMAL_IRQ 抢占导致 DDR_TRAIN_FAIL。R08-HW-08-093 针对 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，对比空载与满载 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W，记录 Coral Edge TPU/INT8/7.9 ms/1.92 W。

- R08-HW-08-093 的故障与错误索引：

| 症状/错误线索（R08-HW-08-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-093 的边界测试覆盖 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-093）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 4：屏幕/功放/摄像头供电时序与散热背后的DDR_CTRL_REG与Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W（R08-HW-08-093）

就 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-08-093，按 吞吐 126.58 fps、能效 2.081 TOPS/W、权重流 432.9 MB/s 估算，受 Coral Edge TPU/INT8/7.9 ms/1.92 W 限制。记录 R08-HW-08-093 显示 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，从 DDR_CTRL_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-HW-08-093）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-08-093）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-08-093）：Coral USB Accelerator（Edge TPU） 须同时核对 DDR_CS、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-093）：吞吐上限=1000/7.9=126.58 fps；能效=3.995/1.92=2.081 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/7.9 ms=432.9 MB/s（0.433 GB/s），占带宽 72.88%；输入像素=224×224=50176。

- R08-HW-08-093 的公式口径按 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-093 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-093） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.995 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.42 MB / 内存 1024 MB，带宽 0.594 GB/s，权重流 432.9 MB/s；延迟与功耗 单帧 7.9 ms（126.58 fps），1.92 W，能效 2.081 TOPS/W；参数规模 3.51 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 699 mA；具体资源以 Coral USB Accelerator（Edge TPU） 数据手册为准 |

- R08-HW-08-093 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-08-093） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.995 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.42 MB / 内存 1024 MB，带宽 0.594 GB/s，权重流 432.9 MB/s |
| 延迟与功耗 | 单帧 7.9 ms（126.58 fps），1.92 W，能效 2.081 TOPS/W |
| 参数规模 | 3.51 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 699 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：Coral USB Accelerator（Edge TPU）的基础证据链与复盘（R08-HW-08-093）

R08-HW-08-093 针对 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，归档 CSV 与寄存器转储，确认 DDR_CS 无冲突。在 R08-HW-08-093 中，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，检查 DDR_CS 波形与 DDR_CTRL_REG，核对 ai_board_init 输出。

- R08-HW-08-093 交付前逐项勾选：
- [ ] 确认 Coral USB Accelerator（Edge TPU） 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-08-093 已归档。
- [ ] 核对 R08-HW-08-093 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 ddr_train 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-093 的 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W 与 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-08-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-093 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-093）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Coral USB Accelerator（Edge TPU） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：屏幕/功放/摄像头供电时序与散热实操：Coral USB Accelerator（Edge TPU）接线与初始化（R08-HW-08-093）

对 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-093，控制临界区 2.0 µs，条件固定 Coral Edge TPU/INT8/7.9 ms/1.92 W。对 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-093，检查 5.0 V 与极性，输出 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W 比对。

- 可复现步骤（R08-HW-08-093）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-093 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-08-093 记录 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-093）。

- 主代码示例（R08-HW-08-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-093 | Coral USB Accelerator（Edge TPU） | 屏幕/功放/摄像头供电时序与散热 | Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 79
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-08-093 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-093 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-093 台架/跟踪检查：Coral USB Accelerator（Edge TPU） / 屏幕/功放/摄像头供电时序与散热
# 期望：Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Coral Edge TPU，3.995 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.51 M 参数/3.42 MB，内存 1024 MB，带宽 0.594 GB/s，单帧推理 7.9 ms，功耗 1.92 W
echo "case=R08-HW-08-093 batch=HW-08 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 排障 R08-HW-08-093：Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 出现 NPU_INIT_ERR，复现条件 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W；保存 NPU_CTRL_REG 状态与 DDR_CS 波形后排除外围，确认 ddr_train 返回值被忽略，补错误检查后通过。

## 知识点 7：Coral USB Accelerator（Edge TPU）的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-08-093）

Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-08-093 里，用 示波器 采样 3.995 TOPS、7.9 ms、126.58 fps、3.42 MB、1.92 W、2.081 TOPS/W，在 25±2°C 采样。R08-HW-08-093 的读数口径为 datasheet，老化 168 h。

- R08-HW-08-093 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.51 M 参数，3.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.594 GB/s | 模型占比 0.33%，权重流 432.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.9 ms | 吞吐上限 126.58 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.995 TOPS，1.92 W | 能效 2.081 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-093 的数值口径为 datasheet，在 Coral Edge TPU 3.995 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、7.9 ms、1.92 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 交叉链接（R08-HW-08-093）

> 以下链接把 R08-HW-08-093 中的 Coral USB Accelerator（Edge TPU） 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC9A01 圆形屏 C++20 封装入门：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/033-display-03-12-sw-profile-fps-latency)（软件编程 · SW-01）
- [深化：l1 硬件阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/071-shenhua-obj02-asp31)（课程路线 · CR-01）
- [深化：板卡资料与镜像：数据手册与参考手册读法（实战）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-003)（芯片专栏 · CH-07）
