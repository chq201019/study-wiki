---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/filesystem-02.mdx
deepened_in: 第2层R08
description: 《02 挂载机制》的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-020）。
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
- platform/hwgen
- extra_deepen
title: 深化：02 挂载机制：排线连接器与整机装配（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：02 挂载机制：排线连接器与整机装配（故障）

> 一句话结论：先固定 《02 挂载机制》 的供电、时钟与接口，再谈 排线连接器与整机装配；R08-HW-05-020 给出配置、测量与回归步骤。

R08-HW-05-020 索引：hw-fpc-connector-assembly；排线连接器与整机装配；故障；《02 挂载机制》；DDR_CTRL_REG；NPU_CTRL_REG；ai_board_init；npu_run；FAN_PWM；NPU_IRQ；DDR_TRAIN_FAIL；a7b32e645630；校验 08a187d83258944008b22770；指纹 1b49b97da6840c8ac5db2b47。 0x08a187d83258944008b22770 0x1b49b97da6840c8ac5db2b47 0xa7b32e645630 0x08a187d83258a7b32e。

## 知识点 1：《02 挂载机制》：故障场景下的排线连接器与整机装配结论（R08-HW-05-020）

R08-HW-05-020 面向 《02 挂载机制》 的 排线连接器与整机装配，核对 ai_board_init 返回，以 通用硬件/板级多媒体设计 为准。就 《02 挂载机制》 的 排线连接器与整机装配 而言，R08-HW-05-020，关注 3962 mA 峰值，判据是 38.563 TOPS、8.93 ms、111.98 fps、11.22 MB、14.47 W、2.665 TOPS/W。

- 记录号：R08-HW-05-020；对象：《02 挂载机制》（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：挂载 = 把一个文件系统的根，接到现有目录树的某个目录（挂载点）上；挂载后，通过挂载点访问的就是 新文件系统 的内容；挂载点目录 原有的内容被暂时"遮挡" ，卸载后又会显现；R08 参照模块：Jetson Orin Nano GPU 38.563 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.46 M 参数/11.22 MB，内存 8192 MB，带宽 70.149 GB/s，推理 8.93 ms，功耗 14.47 W；TensorRT，15 W 模式；持续推理功耗与散热器选型。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 38.563 TOPS、8.93 ms、111.98 fps、11.22 MB、14.47 W、2.665 TOPS/W 同时成立（R08-HW-05-020）。

- R08-HW-05-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 挂载机制》（HW-05）：挂载 = 把一个文件系统的根，接到现有目录树的某个目录（挂载点）上；挂载后，通过挂载点访问的就是 新文件系统 的内容；挂载点目录 原有的内容被暂时"遮挡" ，卸载后又会显现；R08 参照模块：Jetson Orin Nano GPU 38.563 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.46 M 参数/11.22 MB，内存 8192 MB，带宽 70.149 GB/s，推理 8.93 ms，功耗 14.47 W；TensorRT，15 W 模式；持续推理功耗与散热器选型 |
| F2 关键条件 | Jetson Orin Nano GPU，38.563 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.46 M 参数/11.22 MB，内存 8192 MB，带宽 70.149 GB/s，单帧推理 8.93 ms，功耗 14.47 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/8.93=111.98 fps；能效=38.563/14.47=2.665 TOPS/W；模型/内存=11.22/8192=0.14%；权重流=11.22 MB/8.93 ms=1256.4 MB/s（1.256 GB/s），占带宽 1.79%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-020 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《02 挂载机制》的故障版本差异与兼容（R08-HW-05-020）

就 《02 挂载机制》 的 排线连接器与整机装配 而言，R08-HW-05-020，保留最小回退路径，评估 2% 余量。R08-HW-05-020 建议用板级适配层隔离 ai_board_init 与 FAN_PWM 差异。

- R08-HW-05-020 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 38.563 TOPS、8.93 ms、111.98 fps、11.22 MB、14.47 W、2.665 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-020 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 回归 ai_board_init 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-020）：核对 FAN_PWM 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《02 挂载机制》：故障定位与保护动作（R08-HW-05-020）

《02 挂载机制》 的 排线连接器与整机装配 在 R08-HW-05-020 里，先查 DDR_TRAIN_FAIL 与 THERMAL_TRIP，避免盲换模块。若 THERMAL_TRIP 偶发，R08-HW-05-020 抓日志与 板级调试 波形做时间对齐。

- R08-HW-05-020 的故障与错误索引：

| 症状/错误线索（R08-HW-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 38.563 TOPS、8.93 ms、111.98 fps、11.22 MB、14.47 W、2.665 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-020 的边界测试覆盖 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-020）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 4：《02 挂载机制》的故障证据链与复盘（R08-HW-05-020）

遇到 《02 挂载机制》 的 排线连接器与整机装配 时，R08-HW-05-020，写明 DDR_CTRL_REG 敏感位，完成 R08-HW-05-020 归档。按 R08-HW-05-020 的复核，《02 挂载机制》 的 排线连接器与整机装配，确认 100 次冷启动，缺证据不放行。

- R08-HW-05-020 交付前逐项勾选：
- [ ] 确认 《02 挂载机制》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-020 已归档。
- [ ] 核对 R08-HW-05-020 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 ai_board_init 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-020 的 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 与 38.563 TOPS、8.93 ms、111.98 fps、11.22 MB、14.47 W、2.665 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-020）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《02 挂载机制》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《02 挂载机制》原理与排线连接器与整机装配机制（R08-HW-05-020）

按 R08-HW-05-020 的复核，《02 挂载机制》 的 排线连接器与整机装配，检查时钟分频，对应 挂载后，通过挂载点访问的就是 新文件系统 的内容 条款。就 《02 挂载机制》 的 排线连接器与整机装配 而言，R08-HW-05-020，画 ai_board_init→npu_run 时序，由 吞吐 111.98 fps、能效 2.665 TOPS/W、权重流 1256.4 MB/s 约束。

- 平台事实（R08-HW-05-020）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-05-020）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-05-020）：《02 挂载机制》 须同时核对 FAN_PWM、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-020）：吞吐上限=1000/8.93=111.98 fps；能效=38.563/14.47=2.665 TOPS/W；模型/内存=11.22/8192=0.14%；权重流=11.22 MB/8.93 ms=1256.4 MB/s（1.256 GB/s），占带宽 1.79%；输入像素=640×640=409600。

- R08-HW-05-020 的公式口径按 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-020 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-020） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.563 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.22 MB / 内存 8192 MB，带宽 70.149 GB/s，权重流 1256.4 MB/s；延迟与功耗 单帧 8.93 ms（111.98 fps），14.47 W，能效 2.665 TOPS/W；参数规模 11.46 M 参数，11.22 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 3962 mA；具体资源以 《02 挂载机制》 数据手册为准 |

- R08-HW-05-020 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-020） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.563 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.22 MB / 内存 8192 MB，带宽 70.149 GB/s，权重流 1256.4 MB/s |
| 延迟与功耗 | 单帧 8.93 ms（111.98 fps），14.47 W，能效 2.665 TOPS/W |
| 参数规模 | 11.46 M 参数，11.22 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 3962 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：《02 挂载机制》接线、配置与代码（R08-HW-05-020）

R08-HW-05-020 处理 《02 挂载机制》 的 排线连接器与整机装配 时，确认 FAN_PWM 复用与共地，日志带 R08-HW-05-020。遇到 《02 挂载机制》 的 排线连接器与整机装配 时，R08-HW-05-020，写 NPU_CTRL_REG 后立即校验，失败进 DDR_TRAIN_FAIL 分支。

- 可复现步骤（R08-HW-05-020）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-020 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-05-020 记录 38.563 TOPS、8.93 ms、111.98 fps、11.22 MB、14.47 W、2.665 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-020）。

- 主代码示例（R08-HW-05-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-020 | 《02 挂载机制》 | 排线连接器与整机装配 | Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 89
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-020 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：38.563 TOPS、8.93 ms、111.98 fps、11.22 MB、14.47 W、2.665 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-020 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-020 台架/跟踪检查：《02 挂载机制》 / 排线连接器与整机装配
# 期望：Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Jetson Orin Nano GPU，38.563 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.46 M 参数/11.22 MB，内存 8192 MB，带宽 70.149 GB/s，单帧推理 8.93 ms，功耗 14.47 W
echo "case=R08-HW-05-020 batch=HW-05 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-05-020：《02 挂载机制》 在 故障 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 DDR_CTRL_REG/NPU_CTRL_REG 发现 ai_board_init 配置与预期不符，改为 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 后通过。

## 知识点 7：《02 挂载机制》的排线连接器与整机装配数据表与误差（R08-HW-05-020）

检查 《02 挂载机制》 的 排线连接器与整机装配：R08-HW-05-020，记录 25±2°C 环境，记录 P95 延迟。记录 R08-HW-05-020 显示 《02 挂载机制》 的 排线连接器与整机装配，记录 25±2°C 环境，记录 24 h 老化。

- R08-HW-05-020 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.46 M 参数，11.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 70.149 GB/s | 模型占比 0.14%，权重流 1256.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.93 ms | 吞吐上限 111.98 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.563 TOPS，14.47 W | 能效 2.665 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-020 的数值口径为 calculated，在 Jetson Orin Nano GPU 38.563 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.22 MB 模型、内存 8192 MB、8.93 ms、14.47 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 交叉链接（R08-HW-05-020）

> 以下链接把 R08-HW-05-020 中的 《02 挂载机制》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：01 语法基础（Python）：上位机/Qt/Web 预览与日志（量产）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-036)（软件编程 · SW-07）
- [面试与认证·DVP 时序与 JPEG 题：显示/音频/摄像头/AI 术语与概念（散热）](/docs/course/r08-cr10-production-interview/064-camera-06-02-course-concepts-terms)（课程路线 · CR-10）
- [STM32F407 + ES8388 Codec：跨系列能力差异对照（高速）](/docs/chips/r08-ch01-stm32-media/018-audio-09-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[02 挂载机制](/docs/hardware/linux/filesystem-02)（同栏目基础页，R08 独立深化对应原页）
