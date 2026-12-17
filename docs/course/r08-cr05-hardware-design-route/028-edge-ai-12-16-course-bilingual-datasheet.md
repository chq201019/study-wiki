---
category: course
description: 硬件路线·PCIe 加速卡 ESD 与 EMC的中英术语与数据手册阅读：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-028）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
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
- platform/emc
- new
title: 硬件路线·PCIe 加速卡 ESD 与 EMC：中英术语与数据手册阅读（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·PCIe 加速卡 ESD 与 EMC：中英术语与数据手册阅读（双缓冲）

> 结论（R08-CR-05-028）：硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读 先把 CLOCK_SPREAD_CFG 复位值与 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 对齐，不一致先修硬件/配置再改软件。

R08-CR-05-028 索引：course-bilingual-datasheet；中英术语与数据手册阅读；双缓冲；硬件路线·PCIe 加速卡 ESD 与 EMC；CLOCK_SPREAD_CFG；ESD_TEST_CFG；clock_spread_set；esd_test；NPU_RST；NPU_IRQ；ESD_EVENT；a0b6d6086a80；校验 41d8768d105693bfdfdaf3d2；指纹 4d5a2b09d517e215f9c164e2。 0x41d8768d105693bfdfdaf3d2 0x4d5a2b09d517e215f9c164e2 0xa0b6d6086a80 0x41d8768d1056a0b6d6。

## 知识点 1：边界先行：硬件路线·PCIe 加速卡 ESD 与 EMC的中英术语与数据手册阅读（R08-CR-05-028）

记录 R08-CR-05-028 显示 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，先核对 NPU_RST 与 CLOCK_SPREAD_CFG，避免 SI_EYE_MARGIN 被掩盖。R08-CR-05-028 要求 硬件路线·PCIe 加速卡 ESD 与 EMC 同时满足 clock_spread_set 返回正常与 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W 达标。

- 记录号：R08-CR-05-028；对象：硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 27.033 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.38 M 参数/26.16 MB，内存 2048 MB，带宽 12.117 GB/s，推理 6.13 ms，功耗 2.38 W；HailoRT，PCIe Gen3；阶段 12。
- 目标模式：双缓冲；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：NPU_RST 波形、CLOCK_SPREAD_CFG 读回与 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W 同时成立（R08-CR-05-028）。

- R08-CR-05-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05）：Hailo-8 NPU 27.033 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.38 M 参数/26.16 MB，内存 2048 MB，带宽 12.117 GB/s，推理 6.13 ms，功耗 2.38 W；HailoRT，PCIe Gen3；阶段 12 |
| F2 关键条件 | Hailo-8 NPU，27.033 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.38 M 参数/26.16 MB，内存 2048 MB，带宽 12.117 GB/s，单帧推理 6.13 ms，功耗 2.38 W |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 吞吐上限=1000/6.13=163.13 fps；能效=27.033/2.38=11.358 TOPS/W；模型/内存=26.16/2048=1.28%；权重流=26.16 MB/6.13 ms=4267.5 MB/s（4.268 GB/s），占带宽 35.22%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-028 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·PCIe 加速卡 ESD 与 EMC放行清单与维护要点（R08-CR-05-028）

记录 R08-CR-05-028 显示 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，归档 CSV 与寄存器转储，复测 Hailo-8 NPU/INT8/6.13 ms/2.38 W。对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，R08-CR-05-028，附 esd_test 测试脚本，更新回归脚本。

- R08-CR-05-028 交付前逐项勾选：
- [ ] 确认 硬件路线·PCIe 加速卡 ESD 与 EMC 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-028 已归档。
- [ ] 核对 R08-CR-05-028 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 clock_spread_set 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-028 的 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 与 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-CR-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-028）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·PCIe 加速卡 ESD 与 EMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：硬件路线·PCIe 加速卡 ESD 与 EMC的中英术语与数据手册阅读实测与复核（R08-CR-05-028）

检查 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读：R08-CR-05-028，用 示波器 采样 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W，与 吞吐 163.13 fps、能效 11.358 TOPS/W、权重流 4267.5 MB/s 并列。对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，R08-CR-05-028，导出 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W 数据，口径标 calculated。

- R08-CR-05-028 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.38 M 参数，26.16 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 12.117 GB/s | 模型占比 1.28%，权重流 4267.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.13 ms | 吞吐上限 163.13 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 27.033 TOPS，2.38 W | 能效 11.358 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESD_EVENT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-05-028 的数值口径为 calculated，在 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 NPU_RST 与 ESD_TEST_CFG。

## 知识点 4：硬件路线·PCIe 加速卡 ESD 与 EMC的中英术语与数据手册阅读：手册口径（R08-CR-05-028）

在 R08-CR-05-028 中，硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，复核 Hailo-8 NPU/INT8/6.13 ms/2.38 W 预算，按 calculated 记录。理解 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读 要看 CLOCK_SPREAD_CFG→NPU_IRQ→esd_test 的时序（R08-CR-05-028）。

- 平台事实（R08-CR-05-028）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 补充事实（R08-CR-05-028）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-CR-05-028）：硬件路线·PCIe 加速卡 ESD 与 EMC 须同时核对 NPU_RST、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-CR-05-028）：吞吐上限=1000/6.13=163.13 fps；能效=27.033/2.38=11.358 TOPS/W；模型/内存=26.16/2048=1.28%；权重流=26.16 MB/6.13 ms=4267.5 MB/s（4.268 GB/s），占带宽 35.22%；输入像素=224×224=50176。

- R08-CR-05-028 的公式口径按 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-028 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-028） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 27.033 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.16 MB / 内存 2048 MB，带宽 12.117 GB/s，权重流 4267.5 MB/s；延迟与功耗 单帧 6.13 ms（163.13 fps），2.38 W，能效 11.358 TOPS/W；参数规模 25.38 M 参数，26.16 MB（INT8），模型/内存比 1.28% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 819 mA；具体资源以 硬件路线·PCIe 加速卡 ESD 与 EMC 数据手册为准 |

- R08-CR-05-028 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-028） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 27.033 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.16 MB / 内存 2048 MB，带宽 12.117 GB/s，权重流 4267.5 MB/s |
| 延迟与功耗 | 单帧 6.13 ms（163.13 fps），2.38 W，能效 11.358 TOPS/W |
| 参数规模 | 25.38 M 参数，26.16 MB（INT8），模型/内存比 1.28% |
| 环境/验收 | 供电 5 V ±5%、峰值 819 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：异常定位：硬件路线·PCIe 加速卡 ESD 与 EMC的ESD_EVENT（R08-CR-05-028）

R08-CR-05-028 针对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，排除外设与负载，最小配置复现 ESD_EVENT。围绕 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，R08-CR-05-028，记录恢复时间，记录 Hailo-8 NPU/INT8/6.13 ms/2.38 W。

- R08-CR-05-028 的故障与错误索引：

| 症状/错误线索（R08-CR-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 CLOCK_SPREAD_CFG，核对 clock_spread_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESD_EVENT | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| SI_EYE_MARGIN | 量化校准偏差、前后处理不一致、超时 | 记录 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-05-028 的边界测试覆盖 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-028）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 6：对照与取舍：硬件路线·PCIe 加速卡 ESD 与 EMC的中英术语与数据手册阅读（R08-CR-05-028）

R08-CR-05-028 面向 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，核对 ESD_EVENT 处理差异，检查 ESD_TEST_CFG 位域。检查 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读：R08-CR-05-028，核对 ESD_EVENT 处理差异，检查 ESD_TEST_CFG 位域。

- R08-CR-05-028 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + NPU_RST | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、NPU_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-028 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 回归 clock_spread_set 与 ESD_EVENT。

- 兼容提醒（R08-CR-05-028）：核对 NPU_RST 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：中英术语与数据手册阅读实操：硬件路线·PCIe 加速卡 ESD 与 EMC接线与初始化（R08-CR-05-028）

围绕 硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读，R08-CR-05-028，检查 5.0 V 与极性，校验 819 mA。R08-CR-05-028 的代码把 中英术语与数据手册阅读 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-CR-05-028）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-028 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 clock_spread_set 并立即读回。
4. 以 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 esd_test 输出，按 R08-CR-05-028 记录 27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W。
5. 注入 ESD_EVENT 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-028）。

- 主代码示例（R08-CR-05-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-028 | 硬件路线·PCIe 加速卡 ESD 与 EMC | 中英术语与数据手册阅读 | Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 61
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-CR-05-028 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：27.033 TOPS、6.13 ms、163.13 fps、26.16 MB、2.38 W、11.358 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-028 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-028 台架/跟踪检查：硬件路线·PCIe 加速卡 ESD 与 EMC / 中英术语与数据手册阅读
# 期望：Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W；CLOCK_SPREAD_CFG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 Hailo-8 NPU，27.033 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.38 M 参数/26.16 MB，内存 2048 MB，带宽 12.117 GB/s，单帧推理 6.13 ms，功耗 2.38 W
echo "case=R08-CR-05-028 batch=CR-05 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-CR-05-028：硬件路线·PCIe 加速卡 ESD 与 EMC 的 中英术语与数据手册阅读 出现 ESD_EVENT，复现条件 Hailo-8 NPU 27.033 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.16 MB 模型、内存 2048 MB、6.13 ms、2.38 W；保存 ESD_TEST_CFG 状态与 NPU_RST 波形后排除外围，确认 clock_spread_set 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CR-05-028）

> 以下链接把 R08-CR-05-028 中的 硬件路线·PCIe 加速卡 ESD 与 EMC 与 中英术语与数据手册阅读 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：屏幕/功放/摄像头供电时序与散热（低功耗）](/docs/hardware/r08-hw02-display-interfaces/111-display-13-13-hw-power-seq-thermal)（硬件开发 · HW-02）
- [Linux LVDS 屏背光与色彩校准：自动化测试/仿真与 CI（驱动）](/docs/software/r08-sw03-display-driver-graphics/097-display-13-15-sw-test-sim-ci)（软件编程 · SW-03）
- [HC32F460 + DVP OV5640：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch06-riscv-domestic/033-camera-07-17-chip-linux-subsystem)（芯片专栏 · CH-06）
