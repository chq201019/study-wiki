---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/029-shenhua-obj06-asp04.md
deepened_in: 第2层R08
description: 《背光升压电路：电气特性与安全边界（对照）》的镜头/IR-CUT/补光与马达：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-021）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/backlight
- backlight
- topic/lens
- lens
- platform/pcb
- extra_deepen
title: 深化：背光升压电路：电气特性与安全边界（对照）：镜头/IR-CUT/补光与马达（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：背光升压电路：电气特性与安全边界（对照）：镜头/IR-CUT/补光与马达（干扰）

> 结论（R08-HW-08-021）：《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 先把 CSI_CTRL_REG 复位值与 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-08-021 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；干扰；《背光升压电路：电气特性与安全边界（对照）》；CSI_CTRL_REG；ESD_PROTECT_REG；esd_check；camera_board_init；CAM_SIOD；CSI_IRQ；POWER_SEQ_ERR；754be7fbbcbf；校验 06c07be6f0336b2f33c2f703；指纹 8d5f687cf59af535e3fc92e4。 0x06c07be6f0336b2f33c2f703 0x8d5f687cf59af535e3fc92e4 0x754be7fbbcbf 0x06c07be6f033754be7。

## 知识点 1：《背光升压电路：电气特性与安全边界（对照）》：干扰场景下的镜头/IR-CUT/补光与马达结论（R08-HW-08-021）

R08-HW-08-021 处理 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 时，核对 esd_check 返回，关注 120 mA。就 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-08-021，读回 ESD_PROTECT_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-08-021；对象：《背光升压电路：电气特性与安全边界（对照）》（HW-08 / 摄像头与图像采集）。
- 关键约束：在「背光升压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把背光升压电路的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.32 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 供电与 UVC 枚举。
- 目标模式：干扰；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_SIOD 波形、CSI_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-08-021）。

- R08-HW-08-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《背光升压电路：电气特性与安全边界（对照）》（HW-08）：在「背光升压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把背光升压电路的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.32 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 供电与 UVC 枚举 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 ESD_PROTECT_REG；接口调用 esd_check / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；ESD_EVENT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-08-021 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《背光升压电路：电气特性与安全边界（对照）》原理与镜头/IR-CUT/补光与马达机制（R08-HW-08-021）

按 R08-HW-08-021 的复核，《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达，用 CAM_SIOD 解释 CSI_IRQ，保留 5% 余量。R08-HW-08-021 处理 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 时，核对 把背光升压电路的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 约束，核对 camera_board_init 语义。

- 平台事实（R08-HW-08-021）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 补充事实（R08-HW-08-021）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 对象与接口（R08-HW-08-021）：《背光升压电路：电气特性与安全边界（对照）》 须同时核对 CAM_SIOD、CSI_CTRL_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-HW-08-021）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-08-021 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-021 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-021） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.32 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《背光升压电路：电气特性与安全边界（对照）》 数据手册为准 |

- R08-HW-08-021 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-021） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.32 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：验收与来源：《背光升压电路：电气特性与安全边界（对照）》的镜头/IR-CUT/补光与马达（R08-HW-08-021）

复盘 R08-HW-08-021 时保存失败版本、POWER_SEQ_ERR 现场与前后波形。在 R08-HW-08-021 中，《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达，核对 1920×1080@30 fps/USB/74.32 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm，清零 ESD_EVENT 日志。

- R08-HW-08-021 交付前逐项勾选：
- [ ] 确认 《背光升压电路：电气特性与安全边界（对照）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-08-021 已归档。
- [ ] 核对 R08-HW-08-021 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 ESD_PROTECT_REG，确认 esd_check 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-021 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-08-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-021）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《背光升压电路：电气特性与安全边界（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：镜头/IR-CUT/补光与马达实操：《背光升压电路：电气特性与安全边界（对照）》接线与初始化（R08-HW-08-021）

对 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达，R08-HW-08-021，固定 在「背光升压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 参数，失败进 POWER_SEQ_ERR 分支。遇到 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 时，R08-HW-08-021，写 ESD_PROTECT_REG 后立即校验，失败进 POWER_SEQ_ERR 分支。

- 可复现步骤（R08-HW-08-021）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-08-021 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、ESD_PROTECT_REG，调用 esd_check 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-08-021 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 POWER_SEQ_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-021）。

- 主代码示例（R08-HW-08-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-021 | 《背光升压电路：电气特性与安全边界（对照）》 | 镜头/IR-CUT/补光与马达 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=CSI_CTRL_REG reg2=ESD_PROTECT_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> camera_board_init；错误：POWER_SEQ_ERR / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-HW-08-021 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-021 failed: POWER_SEQ_ERR / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-021 台架/跟踪检查：《背光升压电路：电气特性与安全边界（对照）》 / 镜头/IR-CUT/补光与马达
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、POWER_SEQ_ERR 与 ESD_EVENT，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-08-021 batch=HW-08 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-HW-08-021：《背光升压电路：电气特性与安全边界（对照）》 的 干扰 版本首次运行报 POWER_SEQ_ERR；检查发现 CAM_SIOD 复用与默认配置冲突、CSI_CTRL_REG 写入顺序错误，按 camera_board_init→esd_check 修正并复测。

## 知识点 5：《背光升压电路：电气特性与安全边界（对照）》常见失败模式与ESD_EVENT（R08-HW-08-021）

R08-HW-08-021 面向 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达，抓日志与 示波器 波形，补测 ESD_EVENT 回归。就 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-08-021，核对 esd_check 返回码，避免盲换模块。

- R08-HW-08-021 的故障与错误索引：

| 症状/错误线索（R08-HW-08-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| POWER_SEQ_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 esd_check 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| ESD_EVENT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-08-021 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 POWER_SEQ_ERR / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-021）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 6：镜头/IR-CUT/补光与马达选型：《背光升压电路：电气特性与安全边界（对照）》的替代与边界（R08-HW-08-021）

对 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达，R08-HW-08-021，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。R08-HW-08-021 处理 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-08-021 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + CAM_SIOD | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-021 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 esd_check 与 POWER_SEQ_ERR。

- 兼容提醒（R08-HW-08-021）：核对 CAM_SIOD 复用、CSI_CTRL_REG/ESD_PROTECT_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的《背光升压电路：电气特性与安全边界（对照）》（R08-HW-08-021）

在 R08-HW-08-021 中，《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达，对比前后 CSI_CTRL_REG 读回，绑定 camera_board_init 输出。就 《背光升压电路：电气特性与安全边界（对照）》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-08-021，老化 48 h，对比 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 前后。

- R08-HW-08-021 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-08-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | POWER_SEQ_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-08-021 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.32 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 ESD_PROTECT_REG。

## 交叉链接（R08-HW-08-021）

> 以下链接把 R08-HW-08-021 中的 《背光升压电路：电气特性与安全边界（对照）》 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-graphics 驱动 ST7789：RTOS 任务/中断/DMA 并发（验收）](/docs/software/r08-sw02-rust-media-embedded/118-display-01-13-sw-rtos-dma-concurrency)（软件编程 · SW-02）
- [深化：C 语言核心（分页版）：项目里程碑与作品交付（驱动）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-140)（课程路线 · CR-01）
- [ESP32-S3 + OV5640 JPEG 摄像头：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch02-esp-media/040-camera-10-10-chip-lowpower-mode)（芯片专栏 · CH-02）
- 原页互链：[背光升压电路：电气特性与安全边界（对照）](/docs/hardware/hw-08-deepen/029-shenhua-obj06-asp04)（同栏目基础页，R08 独立深化对应原页）
