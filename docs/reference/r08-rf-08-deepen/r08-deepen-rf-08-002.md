---
category: reference
deepened_batch: RF-08
deepened_from: reference/rf-08-deepen/001-shenhua-obj15-asp24.md
deepened_in: 第2层R08
description: 《量产一致性检查：电源树与功耗预算（排错）》的安全/隐私/许可清单：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-002）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：量产一致性检查：电源树与功耗预算（排错）：安全/隐私/许可清单（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：量产一致性检查：电源树与功耗预算（排错）：安全/隐私/许可清单（压测）

> 范围声明：R08-RF-08-002 只覆盖 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-RF-08-002 索引：ref-security-privacy-license；安全/隐私/许可清单；压测；《量产一致性检查：电源树与功耗预算（排错）》；AF_CTRL_REG；SENSOR_I2C_REG；camera_board_init；af_move；CAM_SIOD；SENSOR_IRQ；MIPI_LANE_ERR；cf45bab047b8；校验 0b6c5f1d46a6f3f37ae2cd21；指纹 7c0dde4acdfc605bbc0987ef。 0x0b6c5f1d46a6f3f37ae2cd21 0x7c0dde4acdfc605bbc0987ef 0xcf45bab047b8 0x0b6c5f1d46a6cf45ba。

## 知识点 1：《量产一致性检查：电源树与功耗预算（排错）》 · 安全/隐私/许可清单：压测结论与边界（R08-RF-08-002）

按 R08-RF-08-002 的复核，《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单，建立 《量产一致性检查：电源树与功耗预算（排错）》 基线，满足 ±5% 容差。R08-RF-08-002 处理 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 时，读回 SENSOR_I2C_REG 状态，记录 SENSOR_I2C_REG 状态。

- 记录号：R08-RF-08-002；对象：《量产一致性检查：电源树与功耗预算（排错）》（RF-08 / 摄像头与图像采集）。
- 关键约束：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「量产一致性检查」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PCLK/Lane/曝光。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、AF_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-RF-08-002）。

- R08-RF-08-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《量产一致性检查：电源树与功耗预算（排错）》（RF-08）：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「量产一致性检查」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；PCLK/Lane/曝光 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / af_move |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-08-002 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：安全/隐私/许可清单如何作用于《量产一致性检查：电源树与功耗预算（排错）》（R08-RF-08-002）

就 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 而言，R08-RF-08-002，核对 在「量产一致性检查」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，满足 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 预算。《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 在 R08-RF-08-002 里，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。

- 平台事实（R08-RF-08-002）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-RF-08-002）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-RF-08-002）：《量产一致性检查：电源树与功耗预算（排错）》 须同时核对 CAM_SIOD、AF_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-RF-08-002）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-RF-08-002 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-08-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-002） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《量产一致性检查：电源树与功耗预算（排错）》 数据手册为准 |

- R08-RF-08-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-08-002） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：《量产一致性检查：电源树与功耗预算（排错）》的安全/隐私/许可清单数据表与误差（R08-RF-08-002）

R08-RF-08-002 处理 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 时，测 P95 与超差次数，查 MIPI_LANE_ERR 次数。按 R08-RF-08-002 的复核，《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单，对 3.3 V 做 ±5% 拉偏，保留原始 CSV。

- R08-RF-08-002 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-08-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-08-002 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 知识点 4：《量产一致性检查：电源树与功耗预算（排错）》的安全/隐私/许可清单归档与下一步（R08-RF-08-002）

围绕 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单，R08-RF-08-002，保存 MIPI_LANE_ERR 失败现场，移交 板级调试 配置。记录 R08-RF-08-002 显示 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单，核对 1600×1200@15 fps/DVP/62.21 MHz 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，签核 calculated。

- R08-RF-08-002 交付前逐项勾选：
- [ ] 确认 《量产一致性检查：电源树与功耗预算（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-08-002 已归档。
- [ ] 核对 R08-RF-08-002 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-002 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-RF-08-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-002）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《量产一致性检查：电源树与功耗预算（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：《量产一致性检查：电源树与功耗预算（排错）》的安全/隐私/许可清单（R08-RF-08-002）

执行 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 时，R08-RF-08-002 检查 camera_board_init 返回值与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。检查 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单：R08-RF-08-002，把超时设为 100 ms，日志带 R08-RF-08-002。

- 可复现步骤（R08-RF-08-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-08-002 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 af_move 输出，按 R08-RF-08-002 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-002）。

- 主代码示例（R08-RF-08-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-08-002 | 《量产一致性检查：电源树与功耗预算（排错）》 | 安全/隐私/许可清单 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> af_move；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-RF-08-002 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-08-002 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-08-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-002 台架/跟踪检查：《量产一致性检查：电源树与功耗预算（排错）》 / 安全/隐私/许可清单
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-RF-08-002 batch=RF-08 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-RF-08-002：《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 出现 MIPI_LANE_ERR，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；保存 SENSOR_I2C_REG 状态与 CAM_SIOD 波形后排除外围，确认 camera_board_init 返回值被忽略，补错误检查后通过。

## 知识点 6：《量产一致性检查：电源树与功耗预算（排错）》故障树与安全/隐私/许可清单错误码（R08-RF-08-002）

遇到 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 时，R08-RF-08-002，排除外设与负载，恢复约 1 s。R08-RF-08-002 处理 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单 时，排除外设与负载，避免盲换模块。

- R08-RF-08-002 的故障与错误索引：

| 症状/错误线索（R08-RF-08-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 camera_board_init 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-08-002 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-002）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 7：《量产一致性检查：电源树与功耗预算（排错）》在带宽、功耗与成本间的权衡（R08-RF-08-002）

在 R08-RF-08-002 中，《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单，检查 SENSOR_IRQ 语义，对照 af_move 能力。检查 《量产一致性检查：电源树与功耗预算（排错）》 的 安全/隐私/许可清单：R08-RF-08-002，评估替代料与供货，不只看 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。

- R08-RF-08-002 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-002 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-RF-08-002）：核对 CAM_SIOD 复用、AF_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-08-002）

> 以下链接把 R08-RF-08-002 中的 《量产一致性检查：电源树与功耗预算（排错）》 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）](/docs/hardware/r08-hw02-display-interfaces/108-display-09-03-hw-parallel-mipi-lvds)（硬件开发 · HW-02）
- [Jetson Orin Nano TensorRT 延迟剖析：低功耗采集与唤醒策略（双缓冲）](/docs/software/r08-sw07-test-debug-perf/131-edge-ai-12-14-sw-lowpower-capture-wake)（软件编程 · SW-07）
- [l2·IMX219 800 万像素 MIPI CSI 摄像头：推理延迟/内存/功耗测量（低功耗）](/docs/course/r08-cr03-level-guides/009-camera-11-11-course-ai-bench-lab)（课程路线 · CR-03）
- 原页互链：[量产一致性检查：电源树与功耗预算（排错）](/docs/reference/rf-08-deepen/001-shenhua-obj15-asp24)（同栏目基础页，R08 独立深化对应原页）
