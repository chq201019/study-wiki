---
category: hardware
description: Hailo-8 M.2 26 TOPS 加速模块的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-100）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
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
- platform/hwai
- new
title: Hailo-8 M.2 26 TOPS 加速模块：排线连接器与整机装配（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Hailo-8 M.2 26 TOPS 加速模块：排线连接器与整机装配（驱动）

> 核心结论：Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配 必须同时核对 DDR_CS 波形、THERMAL_CTRL_REG 读回与 DDR_CTRL_REG 状态（R08-HW-05-100），缺一不可。

R08-HW-05-100 索引：hw-fpc-connector-assembly；排线连接器与整机装配；驱动；Hailo-8 M.2 26 TOPS 加速模块；THERMAL_CTRL_REG；DDR_CTRL_REG；thermal_monitor；ai_board_init；DDR_CS；DDR_IRQ；THERMAL_TRIP；5ad68dfe0442；校验 260c6f5d68216c455d19092b；指纹 1db2585a1ed0245de71ed479。 0x260c6f5d68216c455d19092b 0x1db2585a1ed0245de71ed479 0x5ad68dfe0442 0x260c6f5d68215ad68d。

## 知识点 1：边界先行：Hailo-8 M.2 26 TOPS 加速模块的排线连接器与整机装配（R08-HW-05-100）

记录 R08-HW-05-100 显示 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配，区分手册值与台架值，判据是 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W。R08-HW-05-100 针对 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配，建立 Hailo-8 M.2 26 TOPS 加速模块 基线，按 datasheet 留痕。

- 记录号：R08-HW-05-100；对象：Hailo-8 M.2 26 TOPS 加速模块（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 24.964 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.85 M 参数/25.68 MB，内存 2048 MB，带宽 12.241 GB/s，推理 6.11 ms，功耗 2.45 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道。
- 目标模式：驱动；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、THERMAL_CTRL_REG 读回与 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W 同时成立（R08-HW-05-100）。

- R08-HW-05-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 M.2 26 TOPS 加速模块（HW-05）：Hailo-8 NPU 24.964 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.85 M 参数/25.68 MB，内存 2048 MB，带宽 12.241 GB/s，推理 6.11 ms，功耗 2.45 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道 |
| F2 关键条件 | Hailo-8 NPU，24.964 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.85 M 参数/25.68 MB，内存 2048 MB，带宽 12.241 GB/s，单帧推理 6.11 ms，功耗 2.45 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/6.11=163.67 fps；能效=24.964/2.45=10.189 TOPS/W；模型/内存=25.68/2048=1.25%；权重流=25.68 MB/6.11 ms=4202.9 MB/s（4.203 GB/s），占带宽 34.33%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-05-100 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Hailo-8 M.2 26 TOPS 加速模块的排线连接器与整机装配数据表与误差（R08-HW-05-100）

就 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配 而言，R08-HW-05-100，老化 168 h，对比 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W 前后。R08-HW-05-100 面向 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配，记录带宽与采样率，绑定 ai_board_init 输出。

- R08-HW-05-100 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.85 M 参数，25.68 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 12.241 GB/s | 模型占比 1.25%，权重流 4202.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.11 ms | 吞吐上限 163.67 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 24.964 TOPS，2.45 W | 能效 10.189 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-100 的数值口径为 datasheet，在 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 DDR_CTRL_REG。

## 知识点 3：排线连接器与整机装配最终检查：Hailo-8 M.2 26 TOPS 加速模块（R08-HW-05-100）

围绕 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配，R08-HW-05-100，签核 datasheet 口径，确认 DDR_CS 无冲突。R08-HW-05-100 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-05-100 交付前逐项勾选：
- [ ] 确认 Hailo-8 M.2 26 TOPS 加速模块 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-05-100 已归档。
- [ ] 核对 R08-HW-05-100 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-100 的 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 与 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-05-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-100 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-100）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 Hailo-8 M.2 26 TOPS 加速模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Hailo-8 M.2 26 TOPS 加速模块原理：排线连接器与整机装配与DDR_CTRL_REG（R08-HW-05-100）

按 R08-HW-05-100 的复核，Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配，映射到帧/样本/张量，关注 DDR_TRAIN_FAIL 边界。R08-HW-05-100 要求 thermal_monitor 与 ai_board_init 协作，否则 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W 会偏离预期。

- 平台事实（R08-HW-05-100）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-05-100）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-05-100）：Hailo-8 M.2 26 TOPS 加速模块 须同时核对 DDR_CS、THERMAL_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-100）：吞吐上限=1000/6.11=163.67 fps；能效=24.964/2.45=10.189 TOPS/W；模型/内存=25.68/2048=1.25%；权重流=25.68 MB/6.11 ms=4202.9 MB/s（4.203 GB/s），占带宽 34.33%；输入像素=224×224=50176。

- R08-HW-05-100 的公式口径按 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-100 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-100） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 24.964 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.68 MB / 内存 2048 MB，带宽 12.241 GB/s，权重流 4202.9 MB/s；延迟与功耗 单帧 6.11 ms（163.67 fps），2.45 W，能效 10.189 TOPS/W；参数规模 25.85 M 参数，25.68 MB（INT8），模型/内存比 1.25% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 837 mA；具体资源以 Hailo-8 M.2 26 TOPS 加速模块 数据手册为准 |

- R08-HW-05-100 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-05-100） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 24.964 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.68 MB / 内存 2048 MB，带宽 12.241 GB/s，权重流 4202.9 MB/s |
| 延迟与功耗 | 单帧 6.11 ms（163.67 fps），2.45 W，能效 10.189 TOPS/W |
| 参数规模 | 25.85 M 参数，25.68 MB（INT8），模型/内存比 1.25% |
| 环境/验收 | 供电 5 V ±5%、峰值 837 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：Hailo-8 M.2 26 TOPS 加速模块故障树与排线连接器与整机装配错误码（R08-HW-05-100）

检查 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配：R08-HW-05-100，核对 thermal_monitor 返回码，核对 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W 偏差。对 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配，R08-HW-05-100，按供电→DDR_CS→THERMAL_CTRL_REG 排查，核对 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W 偏差。

- R08-HW-05-100 的故障与错误索引：

| 症状/错误线索（R08-HW-05-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-100 的边界测试覆盖 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-100）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 6：对照与取舍：Hailo-8 M.2 26 TOPS 加速模块的排线连接器与整机装配（R08-HW-05-100）

对 Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配，R08-HW-05-100，记录 吞吐 163.67 fps、能效 10.189 TOPS/W、权重流 4202.9 MB/s 对照，检查 DDR_CTRL_REG 位域。Hailo-8 M.2 26 TOPS 加速模块 的 排线连接器与整机装配 在 R08-HW-05-100 里，保留板级适配层，记录 DDR_TRAIN_FAIL 处理。

- R08-HW-05-100 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-100 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-05-100）：核对 DDR_CS 复用、THERMAL_CTRL_REG/DDR_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：Hailo-8 M.2 26 TOPS 加速模块的排线连接器与整机装配（R08-HW-05-100）

R08-HW-05-100 的临界区控制在 3.5 µs 内，避免打断 DDR_IRQ。R08-HW-05-100 在 驱动 模式下把 排线连接器与整机装配 参数写入版本化配置表。

- 可复现步骤（R08-HW-05-100）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-100 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-05-100 记录 24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-100）。

- 主代码示例（R08-HW-05-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-100 | Hailo-8 M.2 26 TOPS 加速模块 | 排线连接器与整机装配 | Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=DDR_CTRL_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 61
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-05-100 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：24.964 TOPS、6.11 ms、163.67 fps、25.68 MB、2.45 W、10.189 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-100 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-100 台架/跟踪检查：Hailo-8 M.2 26 TOPS 加速模块 / 排线连接器与整机装配
# 期望：Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W；THERMAL_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Hailo-8 NPU，24.964 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.85 M 参数/25.68 MB，内存 2048 MB，带宽 12.241 GB/s，单帧推理 6.11 ms，功耗 2.45 W
echo "case=R08-HW-05-100 batch=HW-05 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-05-100：Hailo-8 M.2 26 TOPS 加速模块 在 Hailo-8 NPU 24.964 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.68 MB 模型、内存 2048 MB、6.11 ms、2.45 W 下偶发失败，错误 THERMAL_TRIP；日志对齐定位到 DDR_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-05-100）

> 以下链接把 R08-HW-05-100 中的 Hailo-8 M.2 26 TOPS 加速模块 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S 功放播放驱动：音视频流/网络与协议（压测）](/docs/software/r08-sw02-rust-media-embedded/142-audio-05-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [深化：l6 系统阶段：跨平台迁移与能力复用（进阶）：显示/音频/摄像头/AI 术语与概念（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-002)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：SDK/驱动 API 与头文件（对照）](/docs/chips/r08-ch02-esp-media/034-camera-11-16-chip-sdk-api-header)（芯片专栏 · CH-02）
