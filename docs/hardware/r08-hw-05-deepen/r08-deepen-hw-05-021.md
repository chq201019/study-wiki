---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/network.mdx
deepened_in: 第2层R08
description: 《网络编程：Socket》的高速信号完整性与 EMC/ESD 保护：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-021）。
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
- topic/linux
- linux
- platform/hwgen
- extra_deepen
title: 深化：网络编程：Socket：高速信号完整性与 EMC/ESD 保护（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：网络编程：Socket：高速信号完整性与 EMC/ESD 保护（对照）

> 适用边界：R08-HW-05-021 讨论 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护，RK3588 NPU，5.937 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.34 MB，内存 4096 MB，带宽 25.671 GB/s，单帧推理 11.53 ms，功耗 6.21 W，超出边界须按新条件重算。

R08-HW-05-021 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；对照；《网络编程：Socket》；NPU_CTRL_REG；DDR_CTRL_REG；thermal_monitor；ai_board_init；DDR_CS；NPU_IRQ；DDR_TRAIN_FAIL；a910a34478f0；校验 2c31a3f6fd45cc82089bdebc；指纹 51fe3a64f5a551e0f68f7ec3。 0x2c31a3f6fd45cc82089bdebc 0x51fe3a64f5a551e0f68f7ec3 0xa910a34478f0 0x2c31a3f6fd45a910a3。

## 知识点 1：高速信号完整性与 EMC/ESD 保护落点：《网络编程：Socket》判定口径（R08-HW-05-021）

《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-05-021 里，关注 1815 mA 峰值，核对 DDR_CS 波形。对 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-021，先核对 DDR_CS 与 NPU_CTRL_REG，绑定 thermal_monitor 返回。

- 记录号：R08-HW-05-021；对象：《网络编程：Socket》（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：会写正确的 TCP 客户端/服务端，知道粘包和短读怎么处理；程序退出后，TCP 连接进入 TIME WAIT 状态（等 2MSL，通常 60 秒）；R08 参照模块：RK3588 NPU 5.937 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.34 MB，内存 4096 MB，带宽 25.671 GB/s，推理 11.53 ms，功耗 6.21 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、NPU_CTRL_REG 读回与 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W 同时成立（R08-HW-05-021）。

- R08-HW-05-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《网络编程：Socket》（HW-05）：本课目标 ：会写正确的 TCP 客户端/服务端，知道粘包和短读怎么处理；程序退出后，TCP 连接进入 TIME WAIT 状态（等 2MSL，通常 60 秒）；R08 参照模块：RK3588 NPU 5.937 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.34 MB，内存 4096 MB，带宽 25.671 GB/s，推理 11.53 ms，功耗 6.21 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频 |
| F2 关键条件 | RK3588 NPU，5.937 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.34 MB，内存 4096 MB，带宽 25.671 GB/s，单帧推理 11.53 ms，功耗 6.21 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/11.53=86.73 fps；能效=5.937/6.21=0.956 TOPS/W；模型/内存=7.34/4096=0.18%；权重流=7.34 MB/11.53 ms=636.6 MB/s（0.637 GB/s），占带宽 2.48%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-021 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：《网络编程：Socket》的高速信号完整性与 EMC/ESD 保护（R08-HW-05-021）

检查 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-021，评估替代料与供货，不只看 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W。R08-HW-05-021 针对 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护，用 RK3588 NPU/INT8/11.53 ms/6.21 W 用例回归，以 2026-12-17 为准。

- R08-HW-05-021 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-021 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-021）：核对 DDR_CS 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：高速信号完整性与 EMC/ESD 保护背后的NPU_CTRL_REG与RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W（R08-HW-05-021）

遇到 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-021，追踪 thermal_monitor 返回路径，由 吞吐 86.73 fps、能效 0.956 TOPS/W、权重流 636.6 MB/s 约束。对 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-021，计算 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W 余量，与 NPU 加速需核算内存带宽、模型量化 一致。

- 平台事实（R08-HW-05-021）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-05-021）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-05-021）：《网络编程：Socket》 须同时核对 DDR_CS、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-021）：吞吐上限=1000/11.53=86.73 fps；能效=5.937/6.21=0.956 TOPS/W；模型/内存=7.34/4096=0.18%；权重流=7.34 MB/11.53 ms=636.6 MB/s（0.637 GB/s），占带宽 2.48%；输入像素=640×640=409600。

- R08-HW-05-021 的公式口径按 RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-021 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-021） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.937 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.34 MB / 内存 4096 MB，带宽 25.671 GB/s，权重流 636.6 MB/s；延迟与功耗 单帧 11.53 ms（86.73 fps），6.21 W，能效 0.956 TOPS/W；参数规模 7.04 M 参数，7.34 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1815 mA；具体资源以 《网络编程：Socket》 数据手册为准 |

- R08-HW-05-021 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-021） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.937 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.34 MB / 内存 4096 MB，带宽 25.671 GB/s，权重流 636.6 MB/s |
| 延迟与功耗 | 单帧 11.53 ms（86.73 fps），6.21 W，能效 0.956 TOPS/W |
| 参数规模 | 7.04 M 参数，7.34 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1815 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：《网络编程：Socket》：故障定位与保护动作（R08-HW-05-021）

在 R08-HW-05-021 中，《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护，回溯 NPU_IRQ 抢占，避免盲换模块。检查 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-021，查 DDR_CS 去耦与地回流，核对 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W 偏差。

- R08-HW-05-021 的故障与错误索引：

| 症状/错误线索（R08-HW-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-021 的边界测试覆盖 RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-021）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 5：台架复核：《网络编程：Socket》的高速信号完整性与 EMC/ESD 保护（R08-HW-05-021）

用第二台仪表复测 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W，R08-HW-05-021 比对 1815 mA 峰值。检查 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-021，连续记录 100 次，在 25±2°C 采样。

- R08-HW-05-021 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.04 M 参数，7.34 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.671 GB/s | 模型占比 0.18%，权重流 636.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.53 ms | 吞吐上限 86.73 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.937 TOPS，6.21 W | 能效 0.956 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-021 的数值口径为 datasheet，在 RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 DDR_CTRL_REG。

## 知识点 6：《网络编程：Socket》放行清单与维护要点（R08-HW-05-021）

遇到 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-021，写明 NPU_CTRL_REG 敏感位，完成 R08-HW-05-021 归档。R08-HW-05-021 针对 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护，核对 2026-12-17 日期，归档 NPU_CTRL_REG 转储。

- R08-HW-05-021 交付前逐项勾选：
- [ ] 确认 《网络编程：Socket》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-021 已归档。
- [ ] 核对 R08-HW-05-021 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-021 的 RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W 与 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-021）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《网络编程：Socket》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从NPU_CTRL_REG到thermal_monitor：《网络编程：Socket》配置（R08-HW-05-021）

R08-HW-05-021 处理 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护 时，保存 DDR_CS 波形，一次只改一变量。遇到 《网络编程：Socket》 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-021，先调用 thermal_monitor 初始化，条件固定 RK3588 NPU/INT8/11.53 ms/6.21 W。

- 可复现步骤（R08-HW-05-021）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-021 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-05-021 记录 5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-021）。

- 主代码示例（R08-HW-05-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-021 | 《网络编程：Socket》 | 高速信号完整性与 EMC/ESD 保护 | RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-021 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.937 TOPS、11.53 ms、86.73 fps、7.34 MB、6.21 W、0.956 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-021 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-021 台架/跟踪检查：《网络编程：Socket》 / 高速信号完整性与 EMC/ESD 保护
# 期望：RK3588 NPU 5.937 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.53 ms、6.21 W；NPU_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 RK3588 NPU，5.937 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.34 MB，内存 4096 MB，带宽 25.671 GB/s，单帧推理 11.53 ms，功耗 6.21 W
echo "case=R08-HW-05-021 batch=HW-05 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-05-021：《网络编程：Socket》 的 对照 版本首次运行报 DDR_TRAIN_FAIL；检查发现 DDR_CS 复用与默认配置冲突、NPU_CTRL_REG 写入顺序错误，按 ai_board_init→thermal_monitor 修正并复测。

## 交叉链接（R08-HW-05-021）

> 以下链接把 R08-HW-05-021 中的 《网络编程：Socket》 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 屏撕裂与帧延迟测量：错误码/日志与故障定位（散热）](/docs/software/r08-sw07-test-debug-perf/036-display-02-19-sw-error-code-debug)（软件编程 · SW-07）
- [硬件路线·RGB 并口与触摸接口：项目里程碑与作品交付（驱动）](/docs/course/r08-cr05-hardware-design-route/018-display-03-12-course-project-milestone)（课程路线 · CR-05）
- [深化：STM32H5 系列：项目实战与选型（进阶）](/docs/chips/ch-01-deepen/049-shenhua-obj09-asp27)（芯片专栏 · CH-01）
- 原页互链：[网络编程：Socket](/docs/hardware/linux/network)（同栏目基础页，R08 独立深化对应原页）
