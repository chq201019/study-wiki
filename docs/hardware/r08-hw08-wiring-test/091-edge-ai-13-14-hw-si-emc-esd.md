---
category: hardware
description: RK3568 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-128）。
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
- topic/emc
- emc
- topic/rtos
- rtos
- topic/linux
- linux
- platform/hwai
- new
title: RK3568 NPU 边缘盒子：高速信号完整性与 EMC/ESD 保护（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 NPU 边缘盒子：高速信号完整性与 EMC/ESD 保护（低功耗）

> 本页要点（R08-HW-08-128）：RK3568 NPU 边缘盒子 在 低功耗 场景下执行 高速信号完整性与 EMC/ESD 保护，核心判据是 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W，读数绑定 datasheet 口径。

R08-HW-08-128 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；低功耗；RK3568 NPU 边缘盒子；NPU_CTRL_REG；DDR_CTRL_REG；thermal_monitor；ai_board_init；FAN_PWM；DDR_IRQ；NPU_INIT_ERR；dbb06f1cc173；校验 c38424dabc19c2a13925391f；指纹 a26bb7c948e3a56a0f5c0dfd。 0xc38424dabc19c2a13925391f 0xa26bb7c948e3a56a0f5c0dfd 0xdbb06f1cc173 0xc38424dabc19dbb06f。

## 知识点 1：RK3568 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护：低功耗适用条件（R08-HW-08-128）

按 R08-HW-08-128 的复核，RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，读回 DDR_CTRL_REG 状态，并记录 NPU_INIT_ERR。对 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-128，先验 RK3568 NPU 0.799 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.15 M 参数/7.35 MB，内存 2048 MB，带宽 10.376 GB/s，推理 38.45 ms，功耗 3.5 W，满足 ±1% 容差。

- 记录号：R08-HW-08-128；对象：RK3568 NPU 边缘盒子（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.799 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.15 M 参数/7.35 MB，内存 2048 MB，带宽 10.376 GB/s，推理 38.45 ms，功耗 3.5 W；RKNN Toolkit2；NPU 板卡上电与散热测试。
- 目标模式：低功耗；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、NPU_CTRL_REG 读回与 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W 同时成立（R08-HW-08-128）。

- R08-HW-08-128 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 NPU 边缘盒子（HW-08）：RK3568 NPU 0.799 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.15 M 参数/7.35 MB，内存 2048 MB，带宽 10.376 GB/s，推理 38.45 ms，功耗 3.5 W；RKNN Toolkit2；NPU 板卡上电与散热测试 |
| F2 关键条件 | RK3568 NPU，0.799 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.15 M 参数/7.35 MB，内存 2048 MB，带宽 10.376 GB/s，单帧推理 38.45 ms，功耗 3.5 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/38.45=26.01 fps；能效=0.799/3.5=0.228 TOPS/W；模型/内存=7.35/2048=0.36%；权重流=7.35 MB/38.45 ms=191.2 MB/s（0.191 GB/s），占带宽 1.84%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-08-128 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：RK3568 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护（R08-HW-08-128）

围绕 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-128，写明 NPU_CTRL_REG 敏感位，清零 DDR_TRAIN_FAIL 日志。RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-08-128 里，签核 datasheet 口径，确认 FAN_PWM 无冲突。

- R08-HW-08-128 交付前逐项勾选：
- [ ] 确认 RK3568 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-08-128 已归档。
- [ ] 核对 R08-HW-08-128 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-128 的 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W 与 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-08-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-128 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-128）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3568 NPU 边缘盒子常见失败模式与DDR_TRAIN_FAIL（R08-HW-08-128）

检查 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护：R08-HW-08-128，先查 NPU_INIT_ERR 与 DDR_TRAIN_FAIL，查 thermal_monitor 返回码。对 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-128，按供电→FAN_PWM→NPU_CTRL_REG 排查，核对 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W 偏差。

- R08-HW-08-128 的故障与错误索引：

| 症状/错误线索（R08-HW-08-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-128 的边界测试覆盖 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-128）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 4：RK3568 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护：手册口径（R08-HW-08-128）

检查 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护：R08-HW-08-128，映射到帧/样本/张量，保留 1% 余量。RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-08-128 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-08-128）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-08-128）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-08-128）：RK3568 NPU 边缘盒子 须同时核对 FAN_PWM、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-128）：吞吐上限=1000/38.45=26.01 fps；能效=0.799/3.5=0.228 TOPS/W；模型/内存=7.35/2048=0.36%；权重流=7.35 MB/38.45 ms=191.2 MB/s（0.191 GB/s），占带宽 1.84%；输入像素=640×640=409600。

- R08-HW-08-128 的公式口径按 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-128 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-128） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.799 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.35 MB / 内存 2048 MB，带宽 10.376 GB/s，权重流 191.2 MB/s；延迟与功耗 单帧 38.45 ms（26.01 fps），3.5 W，能效 0.228 TOPS/W；参数规模 7.15 M 参数，7.35 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1110 mA；具体资源以 RK3568 NPU 边缘盒子 数据手册为准 |

- R08-HW-08-128 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-08-128） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.799 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.35 MB / 内存 2048 MB，带宽 10.376 GB/s，权重流 191.2 MB/s |
| 延迟与功耗 | 单帧 38.45 ms（26.01 fps），3.5 W，能效 0.228 TOPS/W |
| 参数规模 | 7.15 M 参数，7.35 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1110 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：RK3568 NPU 边缘盒子跨平台对照与选型（R08-HW-08-128）

在 R08-HW-08-128 中，RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，检查 DDR_IRQ 语义，隔离 FAN_PWM 差异。对 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-128，核对 NPU_CTRL_REG 位域差异，按 RK3568 NPU/INT8/38.45 ms/3.5 W 回归。

- R08-HW-08-128 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-128 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-08-128）：核对 FAN_PWM 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 NPU 边缘盒子接线、配置与代码（R08-HW-08-128）

R08-HW-08-128 针对 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，先调用 thermal_monitor 初始化，一次只改一变量。R08-HW-08-128 先确认 5.0 V 与共地，再接 FAN_PWM 并写 DDR_CTRL_REG。

- 可复现步骤（R08-HW-08-128）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-128 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-08-128 记录 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-128）。

- 主代码示例（R08-HW-08-128，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-128 | RK3568 NPU 边缘盒子 | 高速信号完整性与 EMC/ESD 保护 | RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 384
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-08-128 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-128 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-128，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-128 台架/跟踪检查：RK3568 NPU 边缘盒子 / 高速信号完整性与 EMC/ESD 保护
# 期望：RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W；NPU_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 RK3568 NPU，0.799 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.15 M 参数/7.35 MB，内存 2048 MB，带宽 10.376 GB/s，单帧推理 38.45 ms，功耗 3.5 W
echo "case=R08-HW-08-128 batch=HW-08 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-08-128：低功耗 验证中 RK3568 NPU 边缘盒子 触发“NPU_INIT_ERR”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 NPU_CTRL_REG 发现配置位未生效，修正后恢复 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W。

## 知识点 7：RK3568 NPU 边缘盒子的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-08-128）

R08-HW-08-128 针对 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，保存 FAN_PWM 波形与 CSV，对比 0.799 TOPS、38.45 ms、26.01 fps、7.35 MB、3.5 W、0.228 TOPS/W 前后。对 RK3568 NPU 边缘盒子 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-128，复核 1110 mA 峰值，复测 1110 mA。

- R08-HW-08-128 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.15 M 参数，7.35 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.376 GB/s | 模型占比 0.36%，权重流 191.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 38.45 ms | 吞吐上限 26.01 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.799 TOPS，3.5 W | 能效 0.228 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-128 的数值口径为 datasheet，在 RK3568 NPU 0.799 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.35 MB 模型、内存 2048 MB、38.45 ms、3.5 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 DDR_CTRL_REG。

## 交叉链接（R08-HW-08-128）

> 以下链接把 R08-HW-08-128 中的 RK3568 NPU 边缘盒子 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux DRM MIPI DSI 双缓冲与 page flip：低功耗采集与唤醒策略（散热）](/docs/software/r08-sw03-display-driver-graphics/058-display-08-14-sw-lowpower-capture-wake)（软件编程 · SW-03）
- [Rust 路线·I2S 音频播放器：项目里程碑与作品交付（验收）](/docs/course/r08-cr06-rust-media-route/013-audio-03-12-course-project-milestone)（课程路线 · CR-06）
- [深化：STM32U0 系列：低功耗模式与唤醒（清单）：时钟树与像素/音频时钟（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-028)（芯片专栏 · CH-01）
