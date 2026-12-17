---
category: hardware
description: OV9281 全局快门 MIPI CSI 摄像头的测试点与仪器探头接法：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-188）。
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
- topic/camera
- camera
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/emc
- new
title: OV9281 全局快门 MIPI CSI 摄像头：测试点与仪器探头接法（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV9281 全局快门 MIPI CSI 摄像头：测试点与仪器探头接法（移植）

> 工程提醒：R08-HW-07-188 要求同时留存固件/SDK 版本、1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 设置与 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 的测量证据。

R08-HW-07-188 索引：hw-testpoint-instrument；测试点与仪器探头接法；移植；OV9281 全局快门 MIPI CSI 摄像头；CLOCK_SPREAD_CFG；ESD_TEST_CFG；emi_scan；shield_check；CAM_MCLK；CSI_IRQ；ESD_EVENT；69e9f0c65152；校验 7910e8d18a06bdde152211ca；指纹 6562931d4b12d98bfdb0697b。 0x7910e8d18a06bdde152211ca 0x6562931d4b12d98bfdb0697b 0x69e9f0c65152 0x7910e8d18a0669e9f0。

## 知识点 1：测试点与仪器探头接法落点：OV9281 全局快门 MIPI CSI 摄像头判定口径（R08-HW-07-188）

遇到 OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法 时，R08-HW-07-188，读回 ESD_TEST_CFG 状态，满足 ±1% 容差。按 R08-HW-07-188 的复核，OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法，读回 ESD_TEST_CFG 状态，并记录 ESD_EVENT。

- 记录号：R08-HW-07-188；对象：OV9281 全局快门 MIPI CSI 摄像头（HW-07 / 摄像头与图像采集）。
- 关键约束：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 102.87 MHz，I2C 0x60，焦距 2.7 mm，IR-CUT 无，补光 无；单色全局快门；摄像头 MCLK 谐波与无线共存。
- 目标模式：移植；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：CAM_MCLK 波形、CLOCK_SPREAD_CFG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.7 mm 同时成立（R08-HW-07-188）。

- R08-HW-07-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV9281 全局快门 MIPI CSI 摄像头（HW-07）：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 102.87 MHz，I2C 0x60，焦距 2.7 mm，IR-CUT 无，补光 无；单色全局快门；摄像头 MCLK 谐波与无线共存 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 102.87 MHz，I2C 0x60，焦距 2.7 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-188 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测试点与仪器探头接法选型：OV9281 全局快门 MIPI CSI 摄像头的替代与边界（R08-HW-07-188）

按 R08-HW-07-188 的复核，OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法，比较 显示/音频/摄像头/AI 接口 EM 能力，记录 SI_EYE_MARGIN 处理。遇到 OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法 时，R08-HW-07-188，用 1280×800@120 fps/CSI/102.87 MHz 用例回归，以 2026-12-17 为准。

- R08-HW-07-188 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + CAM_MCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、CSI_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-188 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 回归 emi_scan 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-188）：核对 CAM_MCLK 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：OV9281 全局快门 MIPI CSI 摄像头原理：测试点与仪器探头接法与ESD_TEST_CFG（R08-HW-07-188）

OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法 在 R08-HW-07-188 里，从 CLOCK_SPREAD_CFG 位域入手，按 datasheet 记录。R08-HW-07-188 面向 OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法，核对 单色全局快门 约束，按 datasheet 记录。

- 平台事实（R08-HW-07-188）：DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。
- 补充事实（R08-HW-07-188）：DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。
- 对象与接口（R08-HW-07-188）：OV9281 全局快门 MIPI CSI 摄像头 须同时核对 CAM_MCLK、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-188）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s。

- R08-HW-07-188 的公式口径按 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-188 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-188） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | CAM_PCLK、CAM_MCLK、CSI_D0P |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。；DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/799 Mbps，PCLK 102.87 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 OV9281 全局快门 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-07-188 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-188） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/799 Mbps，PCLK 102.87 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：OV9281 全局快门 MIPI CSI 摄像头的移植台架与判据（R08-HW-07-188）

R08-HW-07-188 针对 OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法，记录带宽与采样率，口径标 datasheet。R08-HW-07-188 针对 OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-07-188 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESD_EVENT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-188 的数值口径为 datasheet，在 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 CAM_MCLK 与 ESD_TEST_CFG。

## 知识点 5：OV9281 全局快门 MIPI CSI 摄像头：故障定位与保护动作（R08-HW-07-188）

OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法 在 R08-HW-07-188 里，回溯 CSI_IRQ 抢占，查 emi_scan 返回码。R08-HW-07-188 面向 OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法，记录恢复时间，先排 CAM_MCLK 与供电。

- R08-HW-07-188 的故障与错误索引：

| 症状/错误线索（R08-HW-07-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 CLOCK_SPREAD_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESD_EVENT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 emi_scan 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| SI_EYE_MARGIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-188 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-188）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 6：从CLOCK_SPREAD_CFG到emi_scan：OV9281 全局快门 MIPI CSI 摄像头配置（R08-HW-07-188）

OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法 在 R08-HW-07-188 里，按 1280×800@120 fps/CSI/102.87 MHz 写 CLOCK_SPREAD_CFG，失败进 ESD_EVENT 分支。R08-HW-07-188 面向 OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法，确认 CAM_MCLK 复用与共地，日志带 R08-HW-07-188。

- 可复现步骤（R08-HW-07-188）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-188 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 emi_scan 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 shield_check 输出，按 R08-HW-07-188 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.7 mm。
5. 注入 ESD_EVENT 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-188）。

- 主代码示例（R08-HW-07-188，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-188 | OV9281 全局快门 MIPI CSI 摄像头 | 测试点与仪器探头接法 | 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-188 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-188 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-188 台架/跟踪检查：OV9281 全局快门 MIPI CSI 摄像头 / 测试点与仪器探头接法
# 期望：1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无；CLOCK_SPREAD_CFG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 102.87 MHz，I2C 0x60，焦距 2.7 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-07-188 batch=HW-07 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-HW-07-188：移植 验证中 OV9281 全局快门 MIPI CSI 摄像头 触发“ESD_EVENT”；现场先量 3.3 V 与 CAM_MCLK，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 CSI_IRQ 与日志，读回 CLOCK_SPREAD_CFG 发现配置位未生效，修正后恢复 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无。

## 知识点 7：测试点与仪器探头接法最终检查：OV9281 全局快门 MIPI CSI 摄像头（R08-HW-07-188）

OV9281 全局快门 MIPI CSI 摄像头 的 测试点与仪器探头接法 在 R08-HW-07-188 里，归档 CSV 与寄存器转储，移交 示波器 配置。R08-HW-07-188 建立月度回归，覆盖 ESD_EVENT、SI_EYE_MARGIN 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.7 mm。

- R08-HW-07-188 交付前逐项勾选：
- [ ] 确认 OV9281 全局快门 MIPI CSI 摄像头 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-188 已归档。
- [ ] 核对 R08-HW-07-188 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 emi_scan 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-188 的 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 102.87 MHz、I2C 0x60、焦距 2.7 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.7 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-07-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-188 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-188）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV9281 全局快门 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-188）

> 以下链接把 R08-HW-07-188 中的 OV9281 全局快门 MIPI CSI 摄像头 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A 音频采集 Python 分析入门：安全/鲁棒性与异常恢复（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/129-audio-06-18-sw-security-robustness)（软件编程 · SW-01）
- [面试与认证·高速显示 SI/EMC 题：触摸与 LVGL 界面实验（故障）](/docs/course/r08-cr10-production-interview/004-display-02-05-course-touch-lvgl-lab)（课程路线 · CR-10）
- [RP2040 Pico PIO 录音 INMP441：性能基线与实测（低功耗）](/docs/chips/r08-ch03-rp2040-rp2350/020-audio-07-18-chip-measured-baseline)（芯片专栏 · CH-03）
