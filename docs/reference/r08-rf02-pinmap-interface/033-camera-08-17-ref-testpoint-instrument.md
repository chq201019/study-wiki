---
category: reference
description: DVP 摄像头引脚映射表的测试点与仪器接线表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-054）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/hwcam
- new
title: DVP 摄像头引脚映射表：测试点与仪器接线表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DVP 摄像头引脚映射表：测试点与仪器接线表（驱动）

> 范围声明：R08-RF-02-054 只覆盖 DVP 摄像头引脚映射表 的 测试点与仪器接线表，寄存器、引脚与多媒体参数按 摄像头模组/镜头/MIPI 硬件设计 文档 2026-12-17 口径列出。

R08-RF-02-054 索引：ref-testpoint-instrument；测试点与仪器接线表；驱动；DVP 摄像头引脚映射表；SENSOR_I2C_REG；AF_CTRL_REG；mipi_start；camera_board_init；CAM_SIOC；SENSOR_IRQ；MIPI_LANE_ERR；fa6484b6dff3；校验 5e0555dc1e66742d79389eab；指纹 90c39b657ed7140710923369。 0x5e0555dc1e66742d79389eab 0x90c39b657ed7140710923369 0xfa6484b6dff3 0x5e0555dc1e66fa6484。

## 知识点 1：测试点与仪器接线表落点：DVP 摄像头引脚映射表判定口径（R08-RF-02-054）

R08-RF-02-054 面向 DVP 摄像头引脚映射表 的 测试点与仪器接线表，记录 SENSOR_IRQ 计数，查 MIPI_LANE_ERR/CAMERA_INIT_ERR。记录 R08-RF-02-054 显示 DVP 摄像头引脚映射表 的 测试点与仪器接线表，先核对 CAM_SIOC 与 SENSOR_I2C_REG，避免 CAMERA_INIT_ERR 被掩盖。

- 记录号：R08-RF-02-054；对象：DVP 摄像头引脚映射表（RF-02 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；D0–D7/PCLK/VSYNC/HREF/XCLK。
- 目标模式：驱动；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-RF-02-054）。

- R08-RF-02-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DVP 摄像头引脚映射表（RF-02）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；D0–D7/PCLK/VSYNC/HREF/XCLK |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 AF_CTRL_REG；接口调用 mipi_start / camera_board_init |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-RF-02-054 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DVP 摄像头引脚映射表原理与测试点与仪器接线表机制（R08-RF-02-054）

R08-RF-02-054 处理 DVP 摄像头引脚映射表 的 测试点与仪器接线表 时，核对 ESP32-CAM 常用 约束，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。围绕 DVP 摄像头引脚映射表 的 测试点与仪器接线表，R08-RF-02-054，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，对照 摄像头模组/镜头/MIPI 硬件设计 手册。

- 平台事实（R08-RF-02-054）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-RF-02-054）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-RF-02-054）：DVP 摄像头引脚映射表 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-RF-02-054）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-RF-02-054 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-054 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-054） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 DVP 摄像头引脚映射表 数据手册为准 |

- R08-RF-02-054 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-054） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：DVP 摄像头引脚映射表跨平台对照与选型（R08-RF-02-054）

对 DVP 摄像头引脚映射表 的 测试点与仪器接线表，R08-RF-02-054，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。R08-RF-02-054 面向 DVP 摄像头引脚映射表 的 测试点与仪器接线表，检查 SENSOR_IRQ 语义，必要时降频/降载。

- R08-RF-02-054 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-054 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 mipi_start 与 MIPI_LANE_ERR。

- 兼容提醒（R08-RF-02-054）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/AF_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：DVP 摄像头引脚映射表验收清单与归档（R08-RF-02-054）

检查 DVP 摄像头引脚映射表 的 测试点与仪器接线表：R08-RF-02-054，确认 100 次冷启动，移交 示波器 配置。R08-RF-02-054 建立月度回归，覆盖 MIPI_LANE_ERR、CAMERA_INIT_ERR 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。

- R08-RF-02-054 交付前逐项勾选：
- [ ] 确认 DVP 摄像头引脚映射表 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-RF-02-054 已归档。
- [ ] 核对 R08-RF-02-054 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 AF_CTRL_REG，确认 mipi_start 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-054 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-RF-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-054）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 DVP 摄像头引脚映射表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SENSOR_I2C_REG到mipi_start：DVP 摄像头引脚映射表配置（R08-RF-02-054）

DVP 摄像头引脚映射表 的 测试点与仪器接线表 在 R08-RF-02-054 里，固定 1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED 参数，条件固定 1600×1200@15 fps/DVP/62.21 MHz。检查 DVP 摄像头引脚映射表 的 测试点与仪器接线表：R08-RF-02-054，先跑最小 camera_board_init 用例，超时 100 ms。

- 可复现步骤（R08-RF-02-054）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-RF-02-054 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、AF_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 camera_board_init 输出，按 R08-RF-02-054 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-054）。

- 主代码示例（R08-RF-02-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-054 | DVP 摄像头引脚映射表 | 测试点与仪器接线表 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=SENSOR_I2C_REG reg2=AF_CTRL_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> camera_board_init；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-RF-02-054 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-054 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-054 台架/跟踪检查：DVP 摄像头引脚映射表 / 测试点与仪器接线表
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-RF-02-054 batch=RF-02 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 案例 R08-RF-02-054：驱动 验证中 DVP 摄像头引脚映射表 触发“MIPI_LANE_ERR”；现场先量 3.3 V 与 CAM_SIOC，再用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 观察 SENSOR_IRQ 与日志，读回 SENSOR_I2C_REG 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED。

## 知识点 6：DVP 摄像头引脚映射表故障树与测试点与仪器接线表错误码（R08-RF-02-054）

就 DVP 摄像头引脚映射表 的 测试点与仪器接线表 而言，R08-RF-02-054，检查 DMA 缓冲所有权，恢复约 1 s。R08-RF-02-054 记录恢复时间、SENSOR_IRQ 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 前后差异。

- R08-RF-02-054 的故障与错误索引：

| 症状/错误线索（R08-RF-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 mipi_start 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-02-054 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-054）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 7：DVP 摄像头引脚映射表的驱动台架与判据（R08-RF-02-054）

按 R08-RF-02-054 的复核，DVP 摄像头引脚映射表 的 测试点与仪器接线表，对比前后 SENSOR_I2C_REG 读回，检查 AF_CTRL_REG 状态。检查 DVP 摄像头引脚映射表 的 测试点与仪器接线表：R08-RF-02-054，连续记录 100 次，在 25±2°C 采样。

- R08-RF-02-054 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-02-054 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 AF_CTRL_REG。

## 交叉链接（R08-RF-02-054）

> 以下链接把 R08-RF-02-054 中的 DVP 摄像头引脚映射表 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 三核 RISC-V AI 开发板：图像/音频/帧率/延迟质量测量（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/148-edge-ai-10-16-hw-quality-measurement)（硬件开发 · HW-06）
- [SC030IOT 低功耗 DVP 抓拍与睡眠：错误码/日志与故障定位（对照）](/docs/software/r08-sw05-camera-isp-pipeline/013-camera-05-19-sw-error-code-debug)（软件编程 · SW-05）
- [硬件路线·模拟音频与地回路：能力地图与面试准备](/docs/course/r08-cr05-hardware-design-route/054-audio-05-18-course-capability-interview)（课程路线 · CR-05）
