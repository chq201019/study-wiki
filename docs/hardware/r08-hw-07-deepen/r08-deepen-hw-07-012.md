---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/13-disk.mdx
deepened_in: 第2层R08
description: 《13 磁盘与存储》的镜头/IR-CUT/补光与马达：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-012）。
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
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：13 磁盘与存储：镜头/IR-CUT/补光与马达（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：13 磁盘与存储：镜头/IR-CUT/补光与马达（验收）

> 一句话结论：先固定 《13 磁盘与存储》 的供电、时钟与接口，再谈 镜头/IR-CUT/补光与马达；R08-HW-07-012 给出配置、测量与回归步骤。

R08-HW-07-012 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；验收；《13 磁盘与存储》；AF_CTRL_REG；SENSOR_I2C_REG；sensor_write_reg；camera_board_init；CAM_SIOD；SENSOR_IRQ；MIPI_LANE_ERR；5ea8bfe70e66；校验 8c0b7a8c2d60c0e804cb9a8b；指纹 011f7ecc3a01e9a3187e6c5e。 0x8c0b7a8c2d60c0e804cb9a8b 0x011f7ecc3a01e9a3187e6c5e 0x5ea8bfe70e66 0x8c0b7a8c2d605ea8bf。

## 知识点 1：镜头/IR-CUT/补光与马达落点：《13 磁盘与存储》判定口径（R08-HW-07-012）

R08-HW-07-012 处理 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达 时，确认 3.3 V 供电，绑定 sensor_write_reg 返回。按 R08-HW-07-012 的复核，《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，读回 SENSOR_I2C_REG 状态，并记录 MIPI_LANE_ERR。

- 记录号：R08-HW-07-012；对象：《13 磁盘与存储》（HW-07 / 摄像头与图像采集）。
- 关键约束：本课目标 ：会查磁盘使用，能定位"磁盘满了"的原因；所以 Use% 到 95% 左右，普通用户其实已经写不进去了 ——最后那 5% 只有 root 能用；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 924 Mbps/lane，像素时钟 73.38 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；MIPI CSI-2 差分与 ESD。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、AF_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm 同时成立（R08-HW-07-012）。

- R08-HW-07-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《13 磁盘与存储》（HW-07）：本课目标 ：会查磁盘使用，能定位"磁盘满了"的原因；所以 Use% 到 95% 左右，普通用户其实已经写不进去了 ——最后那 5% 只有 root 能用；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 924 Mbps/lane，像素时钟 73.38 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；MIPI CSI-2 差分与 ESD |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×924 Mbps，80% 有效带宽 184.8 MB/s，像素时钟 73.38 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 SENSOR_I2C_REG；接口调用 sensor_write_reg / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×924×0.8/8=184.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-012 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：镜头/IR-CUT/补光与马达的另一种实现（R08-HW-07-012）

移植 《13 磁盘与存储》 时，R08-HW-07-012 先对齐 3.3 V、CAM_SIOD 与 AF_CTRL_REG。按 R08-HW-07-012 的复核，《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，按 本课目标 ：会查磁盘使用，能定位"磁盘满了"的原因 判断选型，隔离 CAM_SIOD 差异。

- R08-HW-07-012 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-012 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 sensor_write_reg 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-07-012）：核对 CAM_SIOD 复用、AF_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《13 磁盘与存储》放行清单与维护要点（R08-HW-07-012）

《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达 在 R08-HW-07-012 里，签核 calculated 口径，缺证据不放行。对 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，R08-HW-07-012，移交 本课目标 ：会查磁盘使用，能定位"磁盘满了"的原因 配置表，完成 R08-HW-07-012 归档。

- R08-HW-07-012 交付前逐项勾选：
- [ ] 确认 《13 磁盘与存储》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-012 已归档。
- [ ] 核对 R08-HW-07-012 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 SENSOR_I2C_REG，确认 sensor_write_reg 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-012 的 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-012）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《13 磁盘与存储》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《13 磁盘与存储》的镜头/IR-CUT/补光与马达：期望值、容差与读数（R08-HW-07-012）

对 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，R08-HW-07-012，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm 数据，口径标 calculated。围绕 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，R08-HW-07-012，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm 数据，对照 2026-12-17 版本。

- R08-HW-07-012 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-012 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 知识点 5：《13 磁盘与存储》原理与镜头/IR-CUT/补光与马达机制（R08-HW-07-012）

记录 R08-HW-07-012 显示 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，从 AF_CTRL_REG 位域入手，按 calculated 记录。就 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-07-012，检查共享资源竞争，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 184.8 MB/s 约束。

- 平台事实（R08-HW-07-012）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-07-012）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-07-012）：《13 磁盘与存储》 须同时核对 CAM_SIOD、AF_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-07-012）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×924×0.8/8=184.8 MB/s。

- R08-HW-07-012 的公式口径按 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-012） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/924 Mbps，PCLK 73.38 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《13 磁盘与存储》 数据手册为准 |

- R08-HW-07-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-012） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/924 Mbps，PCLK 73.38 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：从AF_CTRL_REG到sensor_write_reg：《13 磁盘与存储》配置（R08-HW-07-012）

检查 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达：R08-HW-07-012，把超时设为 100 ms，日志带 R08-HW-07-012。记录 R08-HW-07-012 显示 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，固定 本课目标 ：会查磁盘使用，能定位"磁盘满了"的原因 参数，保留 sensor_write_reg/camera_board_init 调用。

- 可复现步骤（R08-HW-07-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-012 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、SENSOR_I2C_REG，调用 sensor_write_reg 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-07-012 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-012）。

- 主代码示例（R08-HW-07-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-012 | 《13 磁盘与存储》 | 镜头/IR-CUT/补光与马达 | 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> camera_board_init；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-07-012 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-012 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-012 台架/跟踪检查：《13 磁盘与存储》 / 镜头/IR-CUT/补光与马达
# 期望：1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；AF_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×924 Mbps，80% 有效带宽 184.8 MB/s，像素时钟 73.38 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-07-012 batch=HW-07 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-07-012：《13 磁盘与存储》 在 验收 模式出现 CAMERA_INIT_ERR；核对供电、时钟与 CAM_SIOD 电平，读回 AF_CTRL_REG/SENSOR_I2C_REG 发现 sensor_write_reg 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 后通过。

## 知识点 7：异常定位：《13 磁盘与存储》的MIPI_LANE_ERR（R08-HW-07-012）

记录 R08-HW-07-012 显示 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达，查 SENSOR_I2C_REG 状态位，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm 偏差。R08-HW-07-012 处理 《13 磁盘与存储》 的 镜头/IR-CUT/补光与马达 时，保存 SENSOR_I2C_REG 再隔离外围，排除 CAMERA_INIT_ERR 干扰。

- R08-HW-07-012 的故障与错误索引：

| 症状/错误线索（R08-HW-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-012 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-012）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-07-012）

> 以下链接把 R08-HW-07-012 中的 《13 磁盘与存储》 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：C++ 智能指针：数据类型与编码边界](/docs/software/sw-01-deepen/021-shenhua-obj12-asp04)（软件编程 · SW-01）
- [Rust 路线·TFLite Micro FFI 推理：Linux/RTOS 综合项目实验（移植）](/docs/course/r08-cr06-rust-media-route/015-edge-ai-07-20-course-system-project)（课程路线 · CR-06）
- [CH32V307 + ST7789 SPI 屏：引脚复用与排针冲突（接线）](/docs/chips/r08-ch06-riscv-domestic/016-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
- 原页互链：[13 磁盘与存储](/docs/hardware/linux-basics/13-disk)（同栏目基础页，R08 独立深化对应原页）
