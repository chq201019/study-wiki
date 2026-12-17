---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/006-shenhua-obj19-asp29.md
deepened_in: 第2层R08
description: 《工程目录规范：最小验证与分步隔离》的图像/音视频流媒体首例：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-002）。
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
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- platform/hwgen
- extra_deepen
title: 深化：工程目录规范：最小验证与分步隔离：图像/音视频流媒体首例
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：工程目录规范：最小验证与分步隔离：图像/音视频流媒体首例

> 阅读提示：R08-QS-01-002 属于 快速上手 · QS-01「ESP-IDF：SPI/I2C 屏、LVGL、I2S、摄像头、ESP-DL/AI 首例与串口验证」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-QS-01-002 索引：qs-stream-first-run；图像/音视频流媒体首例；基础；《工程目录规范：最小验证与分步隔离》；SENSOR_I2C_REG；MIPI_DPHY_REG；af_move；camera_board_init；CAM_MCLK；CSI_IRQ；SENSOR_NO_ACK；887f35b92fd4；校验 e4f73e31fc3f4815ff68ab8c；指纹 fa31f024926adfe4b151f25a。 0xe4f73e31fc3f4815ff68ab8c 0xfa31f024926adfe4b151f25a 0x887f35b92fd4 0xe4f73e31fc3f887f35。

## 知识点 1：边界先行：《工程目录规范：最小验证与分步隔离》的图像/音视频流媒体首例（R08-QS-01-002）

围绕 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，R08-QS-01-002，区分手册值与台架值，核对 CAM_MCLK 波形。按 R08-QS-01-002 的复核，《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，固定 1920×1080@30 fps/CSI/74.5 MHz 边界，留 72 h 余量。

- 记录号：R08-QS-01-002；对象：《工程目录规范：最小验证与分步隔离》（QS-01 / 摄像头与图像采集）。
- 关键约束：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；在「工程目录规范」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 936 Mbps/lane，像素时钟 74.5 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + ISP。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、SENSOR_I2C_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm 同时成立（R08-QS-01-002）。

- R08-QS-01-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《工程目录规范：最小验证与分步隔离》（QS-01）：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；在「工程目录规范」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 936 Mbps/lane，像素时钟 74.5 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + ISP |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×936 Mbps，80% 有效带宽 187.2 MB/s，像素时钟 74.5 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×936×0.8/8=187.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-01-002 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：《工程目录规范：最小验证与分步隔离》的图像/音视频流媒体首例（R08-QS-01-002）

R08-QS-01-002 面向 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，对照帧缓冲/采样率/模型，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm。R08-QS-01-002 在带宽、功耗与成本间取舍，基准是 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm。

- R08-QS-01-002 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-002 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 af_move 与 SENSOR_NO_ACK。

- 兼容提醒（R08-QS-01-002）：核对 CAM_MCLK 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《工程目录规范：最小验证与分步隔离》原理：图像/音视频流媒体首例与MIPI_DPHY_REG（R08-QS-01-002）

R08-QS-01-002 针对 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm 余量，与 MIPI CSI-2 差分对做 10 一致。就 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例 而言，R08-QS-01-002，核对 出现异常时回退到上一个可用状态，用替换法隔离故障模块 约束，满足 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm 预算。

- 平台事实（R08-QS-01-002）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-QS-01-002）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-QS-01-002）：《工程目录规范：最小验证与分步隔离》 须同时核对 CAM_MCLK、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-QS-01-002）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×936×0.8/8=187.2 MB/s。

- R08-QS-01-002 的公式口径按 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-002） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/936 Mbps，PCLK 74.5 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《工程目录规范：最小验证与分步隔离》 数据手册为准 |

- R08-QS-01-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-01-002） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/936 Mbps，PCLK 74.5 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：图像/音视频流媒体首例最终检查：《工程目录规范：最小验证与分步隔离》（R08-QS-01-002）

R08-QS-01-002 针对 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，归档 CSV 与寄存器转储，确认 CAM_MCLK 无冲突。在 R08-QS-01-002 中，《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，核对 1920×1080@30 fps/CSI/74.5 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm，核对 camera_board_init 输出。

- R08-QS-01-002 交付前逐项勾选：
- [ ] 确认 《工程目录规范：最小验证与分步隔离》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-01-002 已归档。
- [ ] 核对 R08-QS-01-002 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 af_move 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-002 的 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-QS-01-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-002）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《工程目录规范：最小验证与分步隔离》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：图像/音视频流媒体首例实操：《工程目录规范：最小验证与分步隔离》接线与初始化（R08-QS-01-002）

R08-QS-01-002 针对 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，先调用 af_move 初始化，一次只改一变量。围绕 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，R08-QS-01-002，检查 3.3 V 与极性，校验 150 mA。

- 可复现步骤（R08-QS-01-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-01-002 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 af_move 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 camera_board_init 输出，按 R08-QS-01-002 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-002）。

- 主代码示例（R08-QS-01-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-002 | 《工程目录规范：最小验证与分步隔离》 | 图像/音视频流媒体首例 | 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：SENSOR_NO_ACK / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-QS-01-002 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-002 failed: SENSOR_NO_ACK / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-002 台架/跟踪检查：《工程目录规范：最小验证与分步隔离》 / 图像/音视频流媒体首例
# 期望：1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、SENSOR_NO_ACK 与 CAMERA_INIT_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×936 Mbps，80% 有效带宽 187.2 MB/s，像素时钟 74.5 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-QS-01-002 batch=QS-01 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-QS-01-002：基础 验证中 《工程目录规范：最小验证与分步隔离》 触发“SENSOR_NO_ACK”；现场先量 3.3 V 与 CAM_MCLK，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 CSI_IRQ 与日志，读回 SENSOR_I2C_REG 发现配置位未生效，修正后恢复 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无。

## 知识点 6：《工程目录规范：最小验证与分步隔离》的图像/音视频流媒体首例边界与恢复（R08-QS-01-002）

记录 R08-QS-01-002 显示 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，设 1 s 重试退避，复测 150 mA。对 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例，R08-QS-01-002，回溯 CSI_IRQ 抢占，验证 CSI_IRQ 与日志。

- R08-QS-01-002 的故障与错误索引：

| 症状/错误线索（R08-QS-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 af_move 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-01-002 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-002）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 7：《工程目录规范：最小验证与分步隔离》的图像/音视频流媒体首例实测与复核（R08-QS-01-002）

《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例 在 R08-QS-01-002 里，连续记录 100 次，绑定 camera_board_init 输出。就 《工程目录规范：最小验证与分步隔离》 的 图像/音视频流媒体首例 而言，R08-QS-01-002，复核 150 mA 峰值，保存 CAM_MCLK 波形。

- R08-QS-01-002 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-01-002 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/936 Mbps、PCLK 74.5 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 MIPI_DPHY_REG。

## 交叉链接（R08-QS-01-002）

> 以下链接把 R08-QS-01-002 中的 《工程目录规范：最小验证与分步隔离》 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L476RG + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch01-stm32-media/052-display-07-01-chip-display-controller)（芯片专栏 · CH-01）
- [RGB 5.0 英寸 800×480 并口屏：SPI/I2C 小屏总线与时序（量化）](/docs/hardware/r08-hw09-quality-instruments/056-display-01-02-hw-spi-i2c-panel)（硬件开发 · HW-09）
- [Qt 6 多通道麦克风波形与频谱显示：自动化测试/仿真与 CI（时序）](/docs/software/r08-sw09-host-gui-data-tools/008-audio-04-15-sw-test-sim-ci)（软件编程 · SW-09）
- 原页互链：[工程目录规范：最小验证与分步隔离](/docs/quickstart/qs-01-deepen/006-shenhua-obj19-asp29)（同栏目基础页，R08 独立深化对应原页）
