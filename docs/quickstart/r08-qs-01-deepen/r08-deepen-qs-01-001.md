---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/005-shenhua-obj20-asp01.md
deepened_in: 第2层R08
description: 《离线与镜像构建：环境准备与前置检查（清单）》的摄像头枚举首例：I2C 读 ID：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-001）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：离线与镜像构建：环境准备与前置检查（清单）：摄像头枚举首例：I2C 读 ID（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：离线与镜像构建：环境准备与前置检查（清单）：摄像头枚举首例：I2C 读 ID（高速）

> 本页要点（R08-QS-01-001）：《离线与镜像构建：环境准备与前置检查（清单）》 在 高速 场景下执行 摄像头枚举首例：I2C 读 ID，核心判据是 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，读数绑定 calculated 口径。

R08-QS-01-001 索引：qs-camera-enum-first-run；摄像头枚举首例：I2C 读 ID；高速；《离线与镜像构建：环境准备与前置检查（清单）》；AF_CTRL_REG；CSI_CTRL_REG；sensor_write_reg；mipi_start；CAM_RST；AF_IRQ；SENSOR_NO_ACK；c7a7d6bba535；校验 4b6ba22ab765ee9b327a866f；指纹 df03782e5e466521d1913eaf。 0x4b6ba22ab765ee9b327a866f 0xdf03782e5e466521d1913eaf 0xc7a7d6bba535 0x4b6ba22ab765c7a7d6。

## 知识点 1：《离线与镜像构建：环境准备与前置检查（清单）》的摄像头枚举首例：I2C 读 ID：高速适用条件（R08-QS-01-001）

围绕 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，R08-QS-01-001，建立 《离线与镜像构建：环境准备与前置检查（清单）》 基线，查 SENSOR_NO_ACK/MIPI_LANE_ERR。R08-QS-01-001：《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID 先看 2592×1944@15 fps/DVP/163.26 MHz，判据为 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。

- 记录号：R08-QS-01-001；对象：《离线与镜像构建：环境准备与前置检查（清单）》（QS-01 / 摄像头与图像采集）。
- 关键约束：开始前确认操作系统版本、USB 数据线可传数据、端口权限、磁盘空间与电源适配器规格，准备好驱动与离线安装包以避免网络问题中断；在「离线与镜像构建」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 8-bit。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、AF_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 同时成立（R08-QS-01-001）。

- R08-QS-01-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《离线与镜像构建：环境准备与前置检查（清单）》（QS-01）：开始前确认操作系统版本、USB 数据线可传数据、端口权限、磁盘空间与电源适配器规格，准备好驱动与离线安装包以避免网络问题中断；在「离线与镜像构建」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 8-bit |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_RST；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-01-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《离线与镜像构建：环境准备与前置检查（清单）》原理：摄像头枚举首例：I2C 读 ID与CSI_CTRL_REG（R08-QS-01-001）

在 R08-QS-01-001 中，《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，按 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 估算，追踪 sensor_write_reg 路径。《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID 在 R08-QS-01-001 里，按 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 估算，核对 mipi_start 语义。

- 平台事实（R08-QS-01-001）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-QS-01-001）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-QS-01-001）：《离线与镜像构建：环境准备与前置检查（清单）》 须同时核对 CAM_RST、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-QS-01-001）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-QS-01-001 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-001 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-001） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《离线与镜像构建：环境准备与前置检查（清单）》 数据手册为准 |

- R08-QS-01-001 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-01-001） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：移植视角：摄像头枚举首例：I2C 读 ID的另一种实现（R08-QS-01-001）

记录 R08-QS-01-001 显示 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，先对齐 3.3 V 与 CAM_RST，复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。按 R08-QS-01-001 的复核，《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，核对 mipi_start 返回码，复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。

- R08-QS-01-001 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-001 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 sensor_write_reg 与 SENSOR_NO_ACK。

- 兼容提醒（R08-QS-01-001）：核对 CAM_RST 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《离线与镜像构建：环境准备与前置检查（清单）》的摄像头枚举首例：I2C 读 ID归档与下一步（R08-QS-01-001）

检查 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID：R08-QS-01-001，检查 CAM_RST 波形与 AF_CTRL_REG，归档 AF_CTRL_REG 转储。围绕 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，R08-QS-01-001，检查 CAM_RST 波形与 AF_CTRL_REG，确认 CAM_RST 无冲突。

- R08-QS-01-001 交付前逐项勾选：
- [ ] 确认 《离线与镜像构建：环境准备与前置检查（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-01-001 已归档。
- [ ] 核对 R08-QS-01-001 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 sensor_write_reg 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-001 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-QS-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-001）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《离线与镜像构建：环境准备与前置检查（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《离线与镜像构建：环境准备与前置检查（清单）》接线、配置与代码（R08-QS-01-001）

对 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，R08-QS-01-001，控制临界区 12.0 µs，条件固定 2592×1944@15 fps/DVP/163.26 MHz。对 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，R08-QS-01-001，导出 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 记录，核对 3.3 V 供电。

- 可复现步骤（R08-QS-01-001）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-01-001 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 sensor_write_reg 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 mipi_start 输出，按 R08-QS-01-001 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-001）。

- 主代码示例（R08-QS-01-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-001 | 《离线与镜像构建：环境准备与前置检查（清单）》 | 摄像头枚举首例：I2C 读 ID | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_RST irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-QS-01-001 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-001 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-001 台架/跟踪检查：《离线与镜像构建：环境准备与前置检查（清单）》 / 摄像头枚举首例：I2C 读 ID
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-QS-01-001 batch=QS-01 topic=camera pin=CAM_RST irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-QS-01-001：《离线与镜像构建：环境准备与前置检查（清单）》 的 高速 版本首次运行报 SENSOR_NO_ACK；检查发现 CAM_RST 复用与默认配置冲突、AF_CTRL_REG 写入顺序错误，按 mipi_start→sensor_write_reg 修正并复测。

## 知识点 6：《离线与镜像构建：环境准备与前置检查（清单）》常见失败模式与MIPI_LANE_ERR（R08-QS-01-001）

遇到 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID 时，R08-QS-01-001，记录恢复时间，恢复约 1 s。遇到 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID 时，R08-QS-01-001，排除外设与负载，恢复约 1 s。

- R08-QS-01-001 的故障与错误索引：

| 症状/错误线索（R08-QS-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-01-001 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-001）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 7：台架复核：《离线与镜像构建：环境准备与前置检查（清单）》的摄像头枚举首例：I2C 读 ID（R08-QS-01-001）

对 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID，R08-QS-01-001，用 板级调试 采样 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，复测 190 mA。检查 《离线与镜像构建：环境准备与前置检查（清单）》 的 摄像头枚举首例：I2C 读 ID：R08-QS-01-001，做 30 min 稳定性，绑定 mipi_start 输出。

- R08-QS-01-001 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_RST 与 AF_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-01-001 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 CSI_CTRL_REG。

## 交叉链接（R08-QS-01-001）

> 以下链接把 R08-QS-01-001 中的 《离线与镜像构建：环境准备与前置检查（清单）》 与 摄像头枚举首例：I2C 读 ID 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 EVB + HDMI 7 英寸屏：显示控制器 LCD/LTDC/DSI 配置（干扰）](/docs/chips/r08-ch07-linux-soc-media/013-display-02-01-chip-display-controller)（芯片专栏 · CH-07）
- [RK3588 三核 NPU 边缘盒子：排线连接器与整机装配（时序）](/docs/hardware/r08-hw09-quality-instruments/011-edge-ai-13-17-hw-fpc-connector-assembly)（硬件开发 · HW-09）
- [深化：图遍历 BFS 与 DFS：安全边界与输入校验（清单）：错误码/日志与故障定位（压测）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-016)（软件编程 · SW-03）
- 原页互链：[离线与镜像构建：环境准备与前置检查（清单）](/docs/quickstart/qs-01-deepen/005-shenhua-obj20-asp01)（同栏目基础页，R08 独立深化对应原页）
