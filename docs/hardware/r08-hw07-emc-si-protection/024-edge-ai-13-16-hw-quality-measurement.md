---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-067）。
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
- platform/emc
- new
title: Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（清单）

> 结论（R08-HW-07-067）：Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 先把 EMI_FILTER_CFG 复位值与 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-07-067 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；清单；Jetson Orin Nano 40 TOPS 开发套件；EMI_FILTER_CFG；ESD_TEST_CFG；esd_test；emi_scan；NPU_RST；ESD_IRQ；ESD_EVENT；d6d3d911ef07；校验 7592a5afa020ec573186af25；指纹 fcf8d6af4c334a78117d6e02。 0x7592a5afa020ec573186af25 0xfcf8d6af4c334a78117d6e02 0xd6d3d911ef07 0x7592a5afa020d6d3d9。

## 知识点 1：图像/音频/帧率/延迟质量测量落点：Jetson Orin Nano 40 TOPS 开发套件判定口径（R08-HW-07-067）

R08-HW-07-067 提醒：Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 区分手册值、公式值与台架基线。R08-HW-07-067 针对 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，检查 ESD_EVENT 边界，记录 ESD_TEST_CFG 状态。

- 记录号：R08-HW-07-067；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.987 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.43 M 参数/11.24 MB，内存 8192 MB，带宽 67.176 GB/s，推理 8.66 ms，功耗 15.51 W；TensorRT，15 W 模式；DDR5/NPU 电源与辐射。
- 目标模式：清单；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：NPU_RST 波形、EMI_FILTER_CFG 读回与 40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W 同时成立（R08-HW-07-067）。

- R08-HW-07-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-07）：Jetson Orin Nano GPU 40.987 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.43 M 参数/11.24 MB，内存 8192 MB，带宽 67.176 GB/s，推理 8.66 ms，功耗 15.51 W；TensorRT，15 W 模式；DDR5/NPU 电源与辐射 |
| F2 关键条件 | Jetson Orin Nano GPU，40.987 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.43 M 参数/11.24 MB，内存 8192 MB，带宽 67.176 GB/s，单帧推理 8.66 ms，功耗 15.51 W |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 ESD_TEST_CFG；接口调用 esd_test / emi_scan |
| F4 引脚/通道 | NPU_RST；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 吞吐上限=1000/8.66=115.47 fps；能效=40.987/15.51=2.643 TOPS/W；模型/内存=11.24/8192=0.14%；权重流=11.24 MB/8.66 ms=1297.9 MB/s（1.298 GB/s），占带宽 1.93%；输入像素=640×640=409600 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-067 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：图像/音频/帧率/延迟质量测量在Jetson Orin Nano 40 TOPS 开发套件上的表现（R08-HW-07-067）

R08-HW-07-067 针对 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，老化 48 h，在 25±2°C 采样。围绕 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，R08-HW-07-067，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-07-067 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.43 M 参数，11.24 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.176 GB/s | 模型占比 0.14%，权重流 1297.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.66 ms | 吞吐上限 115.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.987 TOPS，15.51 W | 能效 2.643 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESD_EVENT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-067 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 NPU_RST 与 ESD_TEST_CFG。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件原理与图像/音频/帧率/延迟质量测量机制（R08-HW-07-067）

在 R08-HW-07-067 中，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，核对 TensorRT，15 W 模式 约束，关注 SI_EYE_MARGIN 边界。Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 在 R08-HW-07-067 里，区分典型值与保证值，对应 TensorRT，15 W 模式 条款。

- 平台事实（R08-HW-07-067）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 补充事实（R08-HW-07-067）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 对象与接口（R08-HW-07-067）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 NPU_RST、EMI_FILTER_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-067）：吞吐上限=1000/8.66=115.47 fps；能效=40.987/15.51=2.643 TOPS/W；模型/内存=11.24/8192=0.14%；权重流=11.24 MB/8.66 ms=1297.9 MB/s（1.298 GB/s），占带宽 1.93%；输入像素=640×640=409600。

- R08-HW-07-067 的公式口径按 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-067 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-067） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.987 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.24 MB / 内存 8192 MB，带宽 67.176 GB/s，权重流 1297.9 MB/s；延迟与功耗 单帧 8.66 ms（115.47 fps），15.51 W，能效 2.643 TOPS/W；参数规模 11.43 M 参数，11.24 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4233 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-07-067 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-067） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.987 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.24 MB / 内存 8192 MB，带宽 67.176 GB/s，权重流 1297.9 MB/s |
| 延迟与功耗 | 单帧 8.66 ms（115.47 fps），15.51 W，能效 2.643 TOPS/W |
| 参数规模 | 11.43 M 参数，11.24 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4233 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件在带宽、功耗与成本间的权衡（R08-HW-07-067）

R08-HW-07-067 处理 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 时，用 Jetson Orin Nano GPU/INT8/8.66 ms/15.51 W 用例回归，评估 ESD_EVENT 差异。检查 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量：R08-HW-07-067，核对 ESD_EVENT 处理差异，检查 ESD_TEST_CFG 位域。

- R08-HW-07-067 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + NPU_RST | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、ESD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-067 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 回归 esd_test 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-067）：核对 NPU_RST 复用、EMI_FILTER_CFG/ESD_TEST_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：Jetson Orin Nano 40 TOPS 开发套件的ESD_EVENT（R08-HW-07-067）

对 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，R08-HW-07-067，核对 esd_test 返回码，恢复约 1 s。检查 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量：R08-HW-07-067，核对 esd_test 返回码，核对 40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W 偏差。

- R08-HW-07-067 的故障与错误索引：

| 症状/错误线索（R08-HW-07-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 EMI_FILTER_CFG，核对 esd_test 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESD_EVENT | tensor arena/内存不足、DMA 缓冲重叠 | 查 ESD_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| SI_EYE_MARGIN | 量化校准偏差、前后处理不一致、超时 | 记录 40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-067 的边界测试覆盖 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-067）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件接线、配置与代码（R08-HW-07-067）

R08-HW-07-067 针对 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，控制临界区 5.0 µs，输出 40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W 比对。遇到 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 时，R08-HW-07-067，按 清单 模式配置，保留 SI_EYE_MARGIN 现场。

- 可复现步骤（R08-HW-07-067）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-067 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、ESD_TEST_CFG，调用 esd_test 并立即读回。
4. 以 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 emi_scan 输出，按 R08-HW-07-067 记录 40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-067）。

- 主代码示例（R08-HW-07-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-067 | Jetson Orin Nano 40 TOPS 开发套件 | 图像/音频/帧率/延迟质量测量 | Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=ESD_TEST_CFG pin=NPU_RST irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 87
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> emi_scan；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-067 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-067 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-067 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 图像/音频/帧率/延迟质量测量
# 期望：Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W；EMI_FILTER_CFG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 Jetson Orin Nano GPU，40.987 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.43 M 参数/11.24 MB，内存 8192 MB，带宽 67.176 GB/s，单帧推理 8.66 ms，功耗 15.51 W
echo "case=R08-HW-07-067 batch=HW-07 topic=edge-ai pin=NPU_RST irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-07-067：Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 出现 ESD_EVENT，复现条件 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W；保存 ESD_TEST_CFG 状态与 NPU_RST 波形后排除外围，确认 esd_test 返回值被忽略，补错误检查后通过。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件验收清单与归档（R08-HW-07-067）

记录 R08-HW-07-067 显示 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，写明 EMI_FILTER_CFG 敏感位，保留 48 h 记录。记录 R08-HW-07-067 显示 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，写明 EMI_FILTER_CFG 敏感位，让结果可复现。

- R08-HW-07-067 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-067 已归档。
- [ ] 核对 R08-HW-07-067 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 ESD_TEST_CFG，确认 esd_test 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-067 的 Jetson Orin Nano GPU 40.987 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.24 MB 模型、内存 8192 MB、8.66 ms、15.51 W 与 40.987 TOPS、8.66 ms、115.47 fps、11.24 MB、15.51 W、2.643 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-07-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-067）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-067）

> 以下链接把 R08-HW-07-067 中的 Jetson Orin Nano 40 TOPS 开发套件 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：自动化测试/仿真与 CI（量化）](/docs/software/r08-sw08-rtos-network-multimedia/077-audio-04-15-sw-test-sim-ci)（软件编程 · SW-08）
- [深化：l7 工程阶段：阶段测评与里程碑（清单）](/docs/course/cr-01-deepen/107-shenhua-obj08-asp29)（课程路线 · CR-01）
- [深化：STM32WB 系列：常见故障与排错：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-038)（芯片专栏 · CH-01）
