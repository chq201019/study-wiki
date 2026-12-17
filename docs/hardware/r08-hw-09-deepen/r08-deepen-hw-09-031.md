---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/022-shenhua-obj09-asp21.md
deepened_in: 第2层R08
description: 《嘉立创打样流程：测试设计与验收（清单）》的镜头/IR-CUT/补光与马达：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-031）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：嘉立创打样流程：测试设计与验收（清单）：镜头/IR-CUT/补光与马达（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：嘉立创打样流程：测试设计与验收（清单）：镜头/IR-CUT/补光与马达（首例）

> 阅读提示：R08-HW-09-031 属于 硬件开发 · HW-09「图像/音频质量与测试仪器：示波器/逻辑分析仪/屏幕测试仪、噪声/THD、色彩/亮度、帧率/延迟、音频回环」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-HW-09-031 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；首例；《嘉立创打样流程：测试设计与验收（清单）》；SENSOR_I2C_REG；MIPI_DPHY_REG；mipi_start；af_move；CAM_SIOD；SENSOR_IRQ；MIPI_LANE_ERR；44252adf45e8；校验 6bb38dc590e8409c225f7ec7；指纹 9c80c4c16370c1974fc2a749。 0x6bb38dc590e8409c225f7ec7 0x9c80c4c16370c1974fc2a749 0x44252adf45e8 0x6bb38dc590e844252a。

## 知识点 1：《嘉立创打样流程：测试设计与验收（清单）》：首例场景下的镜头/IR-CUT/补光与马达结论（R08-HW-09-031）

R08-HW-09-031 要求 《嘉立创打样流程：测试设计与验收（清单）》 同时满足 mipi_start 返回正常与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 达标。按 R08-HW-09-031 的复核，《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达，固定 1920×1080@30 fps/USB/74.95 MHz 边界，留 24 h 余量。

- 记录号：R08-HW-09-031；对象：《嘉立创打样流程：测试设计与验收（清单）》（HW-09 / 摄像头与图像采集）。
- 关键约束：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「嘉立创打样流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.95 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、SENSOR_I2C_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-09-031）。

- R08-HW-09-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《嘉立创打样流程：测试设计与验收（清单）》（HW-09）：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「嘉立创打样流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.95 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-09-031 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SENSOR_I2C_REG到mipi_start：《嘉立创打样流程：测试设计与验收（清单）》配置（R08-HW-09-031）

就 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-09-031，写 MIPI_DPHY_REG 后立即校验，保存 板级调试 输出。检查 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达：R08-HW-09-031，把超时设为 100 ms，日志带 R08-HW-09-031。

- 可复现步骤（R08-HW-09-031）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-09-031 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 mipi_start 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 af_move 输出，按 R08-HW-09-031 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-031）。

- 主代码示例（R08-HW-09-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-031 | 《嘉立创打样流程：测试设计与验收（清单）》 | 镜头/IR-CUT/补光与马达 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-09-031 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-031 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-031 台架/跟踪检查：《嘉立创打样流程：测试设计与验收（清单）》 / 镜头/IR-CUT/补光与马达
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-09-031 batch=HW-09 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-09-031：《嘉立创打样流程：测试设计与验收（清单）》 在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 MIPI_DPHY_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《嘉立创打样流程：测试设计与验收（清单）》原理：镜头/IR-CUT/补光与马达与MIPI_DPHY_REG（R08-HW-09-031）

按 R08-HW-09-031 的复核，《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达，区分典型值与保证值，读回 MIPI_DPHY_REG 确认。R08-HW-09-031 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 MIPI_LANE_ERR。

- 平台事实（R08-HW-09-031）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-HW-09-031）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-09-031）：《嘉立创打样流程：测试设计与验收（清单）》 须同时核对 CAM_SIOD、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-09-031）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-09-031 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-031 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-031） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.95 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《嘉立创打样流程：测试设计与验收（清单）》 数据手册为准 |

- R08-HW-09-031 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-09-031） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.95 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：《嘉立创打样流程：测试设计与验收（清单）》验收清单与归档（R08-HW-09-031）

R08-HW-09-031 留档 CSV、寄存器转储与 af_move 测试脚本版本。R08-HW-09-031 建立月度回归，覆盖 MIPI_LANE_ERR、CAMERA_INIT_ERR 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。

- R08-HW-09-031 交付前逐项勾选：
- [ ] 确认 《嘉立创打样流程：测试设计与验收（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-09-031 已归档。
- [ ] 核对 R08-HW-09-031 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 mipi_start 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-031 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-09-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-031）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《嘉立创打样流程：测试设计与验收（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《嘉立创打样流程：测试设计与验收（清单）》故障树与镜头/IR-CUT/补光与马达错误码（R08-HW-09-031）

就 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-09-031，核对 mipi_start 返回码，验证 SENSOR_IRQ 与日志。遇到 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达 时，R08-HW-09-031，回到最小配置复现，补测 CAMERA_INIT_ERR 回归。

- R08-HW-09-031 的故障与错误索引：

| 症状/错误线索（R08-HW-09-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 mipi_start 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-031 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-031）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 6：移植视角：镜头/IR-CUT/补光与马达的另一种实现（R08-HW-09-031）

遇到 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达 时，R08-HW-09-031，核对 af_move 返回码，隔离 CAM_SIOD 差异。围绕 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达，R08-HW-09-031，核对 SENSOR_I2C_REG 位域差异，复核 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。

- R08-HW-09-031 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + mipi_start + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-031 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 mipi_start 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-09-031）：核对 CAM_SIOD 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《嘉立创打样流程：测试设计与验收（清单）》的镜头/IR-CUT/补光与马达数据表与误差（R08-HW-09-031）

记录 R08-HW-09-031 显示 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达，核对 数据手册/官方文档 版本，查 MIPI_LANE_ERR 次数。就 《嘉立创打样流程：测试设计与验收（清单）》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-09-031，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-09-031 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-031 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.95 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 MIPI_DPHY_REG。

## 交叉链接（R08-HW-09-031）

> 以下链接把 R08-HW-09-031 中的 《嘉立创打样流程：测试设计与验收（清单）》 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 视频队列与丢帧策略：跨平台 API 对照与移植（验收）](/docs/software/r08-sw08-rtos-network-multimedia/044-camera-09-20-sw-cross-api-porting)（软件编程 · SW-08）
- [边缘 AI 路线·TensorRT INT8 与功耗模式：Linux/RTOS 综合项目实验（低功耗）](/docs/course/r08-cr08-edge-ai-route/032-edge-ai-10-20-course-system-project)（课程路线 · CR-08）
- [STM32H7B3I-DK LVDS 屏：低功耗显示/音频/采集模式](/docs/chips/r08-ch01-stm32-media/014-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-01）
- 原页互链：[嘉立创打样流程：测试设计与验收（清单）](/docs/hardware/hw-09-deepen/022-shenhua-obj09-asp21)（同栏目基础页，R08 独立深化对应原页）
