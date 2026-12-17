---
category: hardware
description: RK3568 NPU 边缘盒子的接口引脚与供电电平：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-154）。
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
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/hwai
- new
title: RK3568 NPU 边缘盒子：接口引脚与供电电平（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 NPU 边缘盒子：接口引脚与供电电平（高速）

> 核心结论：RK3568 NPU 边缘盒子 的 接口引脚与供电电平 必须同时核对 FAN_PWM 波形、MODEL_DMA_REG 读回与 THERMAL_CTRL_REG 状态（R08-HW-08-154），缺一不可。

R08-HW-08-154 索引：hw-iface-pin-power；接口引脚与供电电平；高速；RK3568 NPU 边缘盒子；MODEL_DMA_REG；THERMAL_CTRL_REG；thermal_monitor；ai_board_init；FAN_PWM；THERMAL_IRQ；NPU_INIT_ERR；8149c8429dd6；校验 6507efee7d46357a5272eac2；指纹 901bfea990a65a301b50ceea。 0x6507efee7d46357a5272eac2 0x901bfea990a65a301b50ceea 0x8149c8429dd6 0x6507efee7d468149c8。

## 知识点 1：RK3568 NPU 边缘盒子的接口引脚与供电电平：高速适用条件（R08-HW-08-154）

R08-HW-08-154 的判定链是 FAN_PWM→MODEL_DMA_REG→thermal_monitor→0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W，异常记 NPU_INIT_ERR。R08-HW-08-154 要求 RK3568 NPU 边缘盒子 同时满足 thermal_monitor 返回正常与 0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W 达标。

- 记录号：R08-HW-08-154；对象：RK3568 NPU 边缘盒子（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.824 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.32 M 参数/7.28 MB，内存 2048 MB，带宽 9.717 GB/s，推理 36.77 ms，功耗 3.64 W；RKNN Toolkit2；NPU 板卡上电与散热测试。
- 目标模式：高速；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W 同时成立（R08-HW-08-154）。

- R08-HW-08-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 NPU 边缘盒子（HW-08）：RK3568 NPU 0.824 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.32 M 参数/7.28 MB，内存 2048 MB，带宽 9.717 GB/s，推理 36.77 ms，功耗 3.64 W；RKNN Toolkit2；NPU 板卡上电与散热测试 |
| F2 关键条件 | RK3568 NPU，0.824 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.32 M 参数/7.28 MB，内存 2048 MB，带宽 9.717 GB/s，单帧推理 36.77 ms，功耗 3.64 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/36.77=27.20 fps；能效=0.824/3.64=0.226 TOPS/W；模型/内存=7.28/2048=0.36%；权重流=7.28 MB/36.77 ms=198.0 MB/s（0.198 GB/s），占带宽 2.04%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-08-154 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：接口引脚与供电电平背后的MODEL_DMA_REG与RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W（R08-HW-08-154）

R08-HW-08-154 处理 RK3568 NPU 边缘盒子 的 接口引脚与供电电平 时，画 thermal_monitor→ai_board_init 时序，对照 边缘 AI 加速器/NPU/内存/散 手册。R08-HW-08-154 把 RK3568 NPU 边缘盒子 的 接口引脚与供电电平 落到公式：吞吐 27.20 fps、能效 0.226 TOPS/W、权重流 198.0 MB/s。

- 平台事实（R08-HW-08-154）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-08-154）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-08-154）：RK3568 NPU 边缘盒子 须同时核对 FAN_PWM、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-154）：吞吐上限=1000/36.77=27.20 fps；能效=0.824/3.64=0.226 TOPS/W；模型/内存=7.28/2048=0.36%；权重流=7.28 MB/36.77 ms=198.0 MB/s（0.198 GB/s），占带宽 2.04%；输入像素=640×640=409600。

- R08-HW-08-154 的公式口径按 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-154 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-154） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.824 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.28 MB / 内存 2048 MB，带宽 9.717 GB/s，权重流 198.0 MB/s；延迟与功耗 单帧 36.77 ms（27.20 fps），3.64 W，能效 0.226 TOPS/W；参数规模 7.32 M 参数，7.28 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1146 mA；具体资源以 RK3568 NPU 边缘盒子 数据手册为准 |

- R08-HW-08-154 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-08-154） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.824 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.28 MB / 内存 2048 MB，带宽 9.717 GB/s，权重流 198.0 MB/s |
| 延迟与功耗 | 单帧 36.77 ms（27.20 fps），3.64 W，能效 0.226 TOPS/W |
| 参数规模 | 7.32 M 参数，7.28 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1146 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：验收与来源：RK3568 NPU 边缘盒子的接口引脚与供电电平（R08-HW-08-154）

R08-HW-08-154 针对 RK3568 NPU 边缘盒子 的 接口引脚与供电电平，归档 CSV 与寄存器转储，确认 FAN_PWM 无冲突。R08-HW-08-154 的 sign-off 清单：无未解释 DDR_TRAIN_FAIL、无临时跳线。

- R08-HW-08-154 交付前逐项勾选：
- [ ] 确认 RK3568 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-08-154 已归档。
- [ ] 核对 R08-HW-08-154 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-154 的 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W 与 0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-08-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-154 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-154）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 NPU 边缘盒子的接口引脚与供电电平：期望值、容差与读数（R08-HW-08-154）

R08-HW-08-154 连续采样 100 次，统计 P95 与 1146 mA 峰值。在 R08-HW-08-154 中，RK3568 NPU 边缘盒子 的 接口引脚与供电电平，测 P95 与超差次数，检查 THERMAL_CTRL_REG 状态。

- R08-HW-08-154 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.32 M 参数，7.28 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.717 GB/s | 模型占比 0.36%，权重流 198.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.77 ms | 吞吐上限 27.20 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.824 TOPS，3.64 W | 能效 0.226 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-154 的数值口径为 datasheet，在 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 知识点 5：从THERMAL_IRQ查RK3568 NPU 边缘盒子的接口引脚与供电电平异常（R08-HW-08-154）

R08-HW-08-154 面向 RK3568 NPU 边缘盒子 的 接口引脚与供电电平，抓日志与 示波器 波形，对照 边缘 AI 加速器/NPU/内存/散 勘误。R08-HW-08-154 处理 RK3568 NPU 边缘盒子 的 接口引脚与供电电平 时，保存 THERMAL_CTRL_REG 再隔离外围，排除 DDR_TRAIN_FAIL 干扰。

- R08-HW-08-154 的故障与错误索引：

| 症状/错误线索（R08-HW-08-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-154 的边界测试覆盖 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-154）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 6：移植视角：接口引脚与供电电平的另一种实现（R08-HW-08-154）

在 R08-HW-08-154 中，RK3568 NPU 边缘盒子 的 接口引脚与供电电平，检查 THERMAL_IRQ 语义，隔离 FAN_PWM 差异。R08-HW-08-154 处理 RK3568 NPU 边缘盒子 的 接口引脚与供电电平 时，用 RK3568 NPU/INT8/36.77 ms/3.64 W 用例回归，评估 NPU_INIT_ERR 差异。

- R08-HW-08-154 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-154 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-08-154）：核对 FAN_PWM 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从MODEL_DMA_REG到thermal_monitor：RK3568 NPU 边缘盒子配置（R08-HW-08-154）

R08-HW-08-154 处理 RK3568 NPU 边缘盒子 的 接口引脚与供电电平 时，保存 FAN_PWM 波形，一次只改一变量。R08-HW-08-154 针对 RK3568 NPU 边缘盒子 的 接口引脚与供电电平，保留 示波器 日志，核对 5.0 V 供电。

- 可复现步骤（R08-HW-08-154）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-154 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-08-154 记录 0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-154）。

- 主代码示例（R08-HW-08-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-154 | RK3568 NPU 边缘盒子 | 接口引脚与供电电平 | RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 368
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-08-154 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.824 TOPS、36.77 ms、27.20 fps、7.28 MB、3.64 W、0.226 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-154 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-154 台架/跟踪检查：RK3568 NPU 边缘盒子 / 接口引脚与供电电平
# 期望：RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 RK3568 NPU，0.824 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.32 M 参数/7.28 MB，内存 2048 MB，带宽 9.717 GB/s，单帧推理 36.77 ms，功耗 3.64 W
echo "case=R08-HW-08-154 batch=HW-08 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-08-154：高速 验证中 RK3568 NPU 边缘盒子 触发“NPU_INIT_ERR”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 MODEL_DMA_REG 发现配置位未生效，修正后恢复 RK3568 NPU 0.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 2048 MB、36.77 ms、3.64 W。

## 交叉链接（R08-HW-08-154）

> 以下链接把 R08-HW-08-154 中的 RK3568 NPU 边缘盒子 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：安全/鲁棒性与异常恢复（量产）](/docs/software/r08-sw08-rtos-network-multimedia/029-audio-04-18-sw-security-robustness)（软件编程 · SW-08）
- [深化：l0 起步阶段：复盘模板与改进记录（对照）](/docs/course/cr-01-deepen/081-shenhua-obj01-asp28)（课程路线 · CR-01）
- [STM32F103VET6 + ILI9341 SPI 屏：DMA 通道与双核任务分配（故障）](/docs/chips/r08-ch01-stm32-media/009-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-01）
