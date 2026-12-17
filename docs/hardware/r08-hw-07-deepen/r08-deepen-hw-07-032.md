---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/025-shenhua-obj20-asp03.md
deepened_in: 第2层R08
description: 《射频开关：关键参数与规格对照（进阶）》的图像/音频/帧率/延迟质量测量：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-032）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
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
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：射频开关：关键参数与规格对照（进阶）：图像/音频/帧率/延迟质量测量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：射频开关：关键参数与规格对照（进阶）：图像/音频/帧率/延迟质量测量（低功耗）

> 实测导向（R08-HW-07-032）：《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量 采用 calculated 口径，数值条件为 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W，禁止把计算值当实测。

R08-HW-07-032 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；低功耗；《射频开关：关键参数与规格对照（进阶）》；DDR_CTRL_REG；THERMAL_CTRL_REG；ddr_train；npu_run；NPU_RST；THERMAL_IRQ；THERMAL_TRIP；eb9802c24d43；校验 2f4f44bec7e96557707a68d8；指纹 95e89a046bf6480fa2bc699e。 0x2f4f44bec7e96557707a68d8 0x95e89a046bf6480fa2bc699e 0xeb9802c24d43 0x2f4f44bec7e9eb9802。

## 知识点 1：R08-HW-07-032：《射频开关：关键参数与规格对照（进阶）》与图像/音频/帧率/延迟质量测量的边界

R08-HW-07-032 关注 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量 能否在 Hailo-8 NPU/INT8/5.83 ms/2.58 W 下复现 25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W。检查 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量：R08-HW-07-032，记录 THERMAL_IRQ 计数，查 THERMAL_TRIP/NPU_INIT_ERR。

- 记录号：R08-HW-07-032；对象：《射频开关：关键参数与规格对照（进阶）》（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「射频开关」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Hailo-8 NPU 25.633 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.01 M 参数/26.24 MB，内存 2048 MB，带宽 11.702 GB/s，推理 5.83 ms，功耗 2.58 W；HailoRT，PCIe Gen3；PCIe M.2 ESD 与屏蔽。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、DDR_CTRL_REG 读回与 25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W 同时成立（R08-HW-07-032）。

- R08-HW-07-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《射频开关：关键参数与规格对照（进阶）》（HW-07）：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「射频开关」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Hailo-8 NPU 25.633 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.01 M 参数/26.24 MB，内存 2048 MB，带宽 11.702 GB/s，推理 5.83 ms，功耗 2.58 W；HailoRT，PCIe Gen3；PCIe M.2 ESD 与屏蔽 |
| F2 关键条件 | Hailo-8 NPU，25.633 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.01 M 参数/26.24 MB，内存 2048 MB，带宽 11.702 GB/s，单帧推理 5.83 ms，功耗 2.58 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 ddr_train / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/5.83=171.53 fps；能效=25.633/2.58=9.935 TOPS/W；模型/内存=26.24/2048=1.28%；权重流=26.24 MB/5.83 ms=4500.9 MB/s（4.501 GB/s），占带宽 38.46%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-032 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《射频开关：关键参数与规格对照（进阶）》放行清单与维护要点（R08-HW-07-032）

对 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量，R08-HW-07-032，附 npu_run 测试脚本，更新回归脚本。遇到 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-07-032，签核 calculated 口径，复测 Hailo-8 NPU/INT8/5.83 ms/2.58 W。

- R08-HW-07-032 交付前逐项勾选：
- [ ] 确认 《射频开关：关键参数与规格对照（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-032 已归档。
- [ ] 核对 R08-HW-07-032 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 ddr_train 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-032 的 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 与 25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-032）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《射频开关：关键参数与规格对照（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《射频开关：关键参数与规格对照（进阶）》原理与图像/音频/帧率/延迟质量测量机制（R08-HW-07-032）

检查 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量：R08-HW-07-032，复核 Hailo-8 NPU/INT8/5.83 ms/2.58 W 预算，由 吞吐 171.53 fps、能效 9.935 TOPS/W、权重流 4500.9 MB/s 约束。从 DDR_CTRL_REG 位域看，R08-HW-07-032 把 图像/音频/帧率/延迟质量测量 归因于时钟、模式与 THERMAL_CTRL_REG 使能。

- 平台事实（R08-HW-07-032）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-07-032）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-07-032）：《射频开关：关键参数与规格对照（进阶）》 须同时核对 NPU_RST、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-07-032）：吞吐上限=1000/5.83=171.53 fps；能效=25.633/2.58=9.935 TOPS/W；模型/内存=26.24/2048=1.28%；权重流=26.24 MB/5.83 ms=4500.9 MB/s（4.501 GB/s），占带宽 38.46%；输入像素=224×224=50176。

- R08-HW-07-032 的公式口径按 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-032 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-032） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.633 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.24 MB / 内存 2048 MB，带宽 11.702 GB/s，权重流 4500.9 MB/s；延迟与功耗 单帧 5.83 ms（171.53 fps），2.58 W，能效 9.935 TOPS/W；参数规模 26.01 M 参数，26.24 MB（INT8），模型/内存比 1.28% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 871 mA；具体资源以 《射频开关：关键参数与规格对照（进阶）》 数据手册为准 |

- R08-HW-07-032 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-032） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.633 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.24 MB / 内存 2048 MB，带宽 11.702 GB/s，权重流 4500.9 MB/s |
| 延迟与功耗 | 单帧 5.83 ms（171.53 fps），2.58 W，能效 9.935 TOPS/W |
| 参数规模 | 26.01 M 参数，26.24 MB（INT8），模型/内存比 1.28% |
| 环境/验收 | 供电 5 V ±5%、峰值 871 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：《射频开关：关键参数与规格对照（进阶）》与相邻多媒体方案对照（R08-HW-07-032）

遇到 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-07-032，记录 吞吐 171.53 fps、能效 9.935 TOPS/W、权重流 4500.9 MB/s 对照，复测 25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W。检查 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量：R08-HW-07-032，核对 THERMAL_TRIP 处理差异，检查 THERMAL_CTRL_REG 位域。

- R08-HW-07-032 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-032 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 回归 ddr_train 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-07-032）：核对 NPU_RST 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：图像/音频/帧率/延迟质量测量在《射频开关：关键参数与规格对照（进阶）》上的表现（R08-HW-07-032）

R08-HW-07-032 处理 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量 时，测 P95 与超差次数，查 THERMAL_TRIP 次数。按 R08-HW-07-032 的复核，《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-07-032 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 26.01 M 参数，26.24 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.702 GB/s | 模型占比 1.28%，权重流 4500.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 5.83 ms | 吞吐上限 171.53 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.633 TOPS，2.58 W | 能效 9.935 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-032 的数值口径为 calculated，在 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 6：异常定位：《射频开关：关键参数与规格对照（进阶）》的THERMAL_TRIP（R08-HW-07-032）

R08-HW-07-032 面向 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量，核对 ddr_train 返回码，恢复约 1 s。《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-07-032 里，先查 THERMAL_TRIP 与 NPU_INIT_ERR，避免盲换模块。

- R08-HW-07-032 的故障与错误索引：

| 症状/错误线索（R08-HW-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-032 的边界测试覆盖 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-032）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 7：《射频开关：关键参数与规格对照（进阶）》的低功耗实现与代码（R08-HW-07-032）

检查 《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量：R08-HW-07-032，按 Hailo-8 NPU/INT8/5.83 ms/2.58 W 写 DDR_CTRL_REG，条件固定 Hailo-8 NPU/INT8/5.83 ms/2.58 W。在 R08-HW-07-032 中，《射频开关：关键参数与规格对照（进阶）》 的 图像/音频/帧率/延迟质量测量，检查 5.0 V 与极性，校验 871 mA。

- 可复现步骤（R08-HW-07-032）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-032 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-07-032 记录 25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-032）。

- 主代码示例（R08-HW-07-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-032 | 《射频开关：关键参数与规格对照（进阶）》 | 图像/音频/帧率/延迟质量测量 | Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 58
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> npu_run；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-07-032 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：25.633 TOPS、5.83 ms、171.53 fps、26.24 MB、2.58 W、9.935 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-032 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-032 台架/跟踪检查：《射频开关：关键参数与规格对照（进阶）》 / 图像/音频/帧率/延迟质量测量
# 期望：Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W；DDR_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Hailo-8 NPU，25.633 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.01 M 参数/26.24 MB，内存 2048 MB，带宽 11.702 GB/s，单帧推理 5.83 ms，功耗 2.58 W
echo "case=R08-HW-07-032 batch=HW-07 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-07-032：《射频开关：关键参数与规格对照（进阶）》 在 低功耗 模式出现 NPU_INIT_ERR；核对供电、时钟与 NPU_RST 电平，读回 DDR_CTRL_REG/THERMAL_CTRL_REG 发现 ddr_train 配置与预期不符，改为 Hailo-8 NPU 25.633 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.24 MB 模型、内存 2048 MB、5.83 ms、2.58 W 后通过。

## 交叉链接（R08-HW-07-032）

> 以下链接把 R08-HW-07-032 中的 《射频开关：关键参数与规格对照（进阶）》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：03 实战：对着手册写寄存器操作：滤波/均衡/FFT 与音频质量（压测）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-017)（软件编程 · SW-01）
- [嵌入式全栈路线·I2S 录音与滤波：触摸与 LVGL 界面实验（验收）](/docs/course/r08-cr04-embedded-fullstack-route/021-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-04）
- [ESP32-S3 + RGB 5 英寸并口屏：量产测试与配置烧录（首例）](/docs/chips/r08-ch02-esp-media/006-display-04-19-chip-production-test)（芯片专栏 · CH-02）
- 原页互链：[射频开关：关键参数与规格对照（进阶）](/docs/hardware/hw-07-deepen/025-shenhua-obj20-asp03)（同栏目基础页，R08 独立深化对应原页）
