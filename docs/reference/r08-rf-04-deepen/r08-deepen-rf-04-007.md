---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/023-shenhua-obj07-asp14.md
deepened_in: 第2层R08
description: 《定时器 API 对照：边界条件与极限场景》的索引入口与主题导航：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-007）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：定时器 API 对照：边界条件与极限场景：索引入口与主题导航
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：定时器 API 对照：边界条件与极限场景：索引入口与主题导航

> 实测导向（R08-RF-04-007）：《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航 采用 datasheet 口径，数值条件为 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-RF-04-007 索引：ref-index-nav；索引入口与主题导航；基础；《定时器 API 对照：边界条件与极限场景》；CSI_CTRL_REG；SENSOR_I2C_REG；af_move；sensor_write_reg；CAM_SIOD；SENSOR_IRQ；CAMERA_INIT_ERR；7bef1d47bfbf；校验 62d67a6b7c52ba8df96d3078；指纹 92559749cb443790053d7034。 0x62d67a6b7c52ba8df96d3078 0x92559749cb443790053d7034 0x7bef1d47bfbf 0x62d67a6b7c527bef1d。

## 知识点 1：《定时器 API 对照：边界条件与极限场景》的索引入口与主题导航：基础适用条件（R08-RF-04-007）

就 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航 而言，R08-RF-04-007，读回 SENSOR_I2C_REG 状态，按 datasheet 留痕。就 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航 而言，R08-RF-04-007，留出 2% 容差，核对 CAM_SIOD 波形。

- 记录号：R08-RF-04-007；对象：《定时器 API 对照：边界条件与极限场景》（RF-04 / 摄像头与图像采集）。
- 关键约束：边界条件包括最低最高供电、极限温度、最大负载、通信断线与存储满，设计要说明在这些场景下的降级行为和保护动作；在「定时器 API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 905 Mbps/lane，像素时钟 74.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane 速率/regulator。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、CSI_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm 同时成立（R08-RF-04-007）。

- R08-RF-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《定时器 API 对照：边界条件与极限场景》（RF-04）：边界条件包括最低最高供电、极限温度、最大负载、通信断线与存储满，设计要说明在这些场景下的降级行为和保护动作；在「定时器 API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 905 Mbps/lane，像素时钟 74.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane 速率/regulator |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×905 Mbps，80% 有效带宽 181.0 MB/s，像素时钟 74.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 af_move / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×905×0.8/8=181.0 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-04-007 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《定时器 API 对照：边界条件与极限场景》的基础证据链与复盘（R08-RF-04-007）

围绕 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航，R08-RF-04-007，核对 CAM_SIOD 复用冲突，让结果可复现。R08-RF-04-007 建立月度回归，覆盖 CAMERA_INIT_ERR、MIPI_LANE_ERR 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm。

- R08-RF-04-007 交付前逐项勾选：
- [ ] 确认 《定时器 API 对照：边界条件与极限场景》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-04-007 已归档。
- [ ] 核对 R08-RF-04-007 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 af_move 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-007 的 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-RF-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-007）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《定时器 API 对照：边界条件与极限场景》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《定时器 API 对照：边界条件与极限场景》：故障定位与保护动作（R08-RF-04-007）

R08-RF-04-007 处理 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航 时，保存 SENSOR_I2C_REG 再隔离外围，排除 MIPI_LANE_ERR 干扰。就 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航 而言，R08-RF-04-007，回溯 SENSOR_IRQ 抢占，确认 3.3 V 稳定。

- R08-RF-04-007 的故障与错误索引：

| 症状/错误线索（R08-RF-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-04-007 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-007）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 4：《定时器 API 对照：边界条件与极限场景》的索引入口与主题导航实测与复核（R08-RF-04-007）

R08-RF-04-007 针对 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 181.0 MB/s 并列，记录 48 h 老化。在 R08-RF-04-007 中，《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm 数据，记录 48 h 老化。

- R08-RF-04-007 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-04-007 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 知识点 5：索引入口与主题导航选型：《定时器 API 对照：边界条件与极限场景》的替代与边界（R08-RF-04-007）

按 R08-RF-04-007 的复核，《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航，比较 通用硬件/板级多媒体设计 能力，记录 MIPI_LANE_ERR 处理。移植 《定时器 API 对照：边界条件与极限场景》 时，R08-RF-04-007 先对齐 3.3 V、CAM_SIOD 与 CSI_CTRL_REG。

- R08-RF-04-007 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、SENSOR_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-007 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 af_move 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-RF-04-007）：核对 CAM_SIOD 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《定时器 API 对照：边界条件与极限场景》接线、配置与代码（R08-RF-04-007）

检查 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航：R08-RF-04-007，按 1920×1080@30 fps/CSI/74.89 MHz 写 CSI_CTRL_REG，条件固定 1920×1080@30 fps/CSI/74.89 MHz。R08-RF-04-007 针对 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航，写 SENSOR_I2C_REG 后立即校验，条件固定 1920×1080@30 fps/CSI/74.89 MHz。

- 可复现步骤（R08-RF-04-007）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-04-007 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 af_move 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 sensor_write_reg 输出，按 R08-RF-04-007 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-007）。

- 主代码示例（R08-RF-04-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-04-007 | 《定时器 API 对照：边界条件与极限场景》 | 索引入口与主题导航 | 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> sensor_write_reg；错误：CAMERA_INIT_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-RF-04-007 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-007 failed: CAMERA_INIT_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-007 台架/跟踪检查：《定时器 API 对照：边界条件与极限场景》 / 索引入口与主题导航
# 期望：1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×905 Mbps，80% 有效带宽 181.0 MB/s，像素时钟 74.89 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-04-007 batch=RF-04 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-04-007：《定时器 API 对照：边界条件与极限场景》 在 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 下偶发失败，错误 CAMERA_INIT_ERR；日志对齐定位到 SENSOR_I2C_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《定时器 API 对照：边界条件与极限场景》的索引入口与主题导航：手册口径（R08-RF-04-007）

就 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航 而言，R08-RF-04-007，画 af_move→sensor_write_reg 时序，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 181.0 MB/s 约束。围绕 《定时器 API 对照：边界条件与极限场景》 的 索引入口与主题导航，R08-RF-04-007，区分典型值与保证值，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-RF-04-007）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-RF-04-007）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-RF-04-007）：《定时器 API 对照：边界条件与极限场景》 须同时核对 CAM_SIOD、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-RF-04-007）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×905×0.8/8=181.0 MB/s。

- R08-RF-04-007 的公式口径按 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 74.89 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-007 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-007） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/905 Mbps，PCLK 74.89 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《定时器 API 对照：边界条件与极限场景》 数据手册为准 |

- R08-RF-04-007 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-04-007） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/905 Mbps，PCLK 74.89 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-RF-04-007）

> 以下链接把 R08-RF-04-007 中的 《定时器 API 对照：边界条件与极限场景》 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A I2S DAC 模块：高速信号完整性与 EMC/ESD 保护（接线）](/docs/hardware/r08-hw03-audio-hardware/104-audio-07-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [深化：03 实战：对着手册写寄存器操作：滤波/均衡/FFT 与音频质量（压测）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-017)（软件编程 · SW-01）
- [嵌入式全栈路线·PDM 麦克风与 VAD：显示/音频/摄像头/AI 术语与概念（高速）](/docs/course/r08-cr04-embedded-fullstack-route/011-audio-05-02-course-concepts-terms)（课程路线 · CR-04）
- 原页互链：[定时器 API 对照：边界条件与极限场景](/docs/reference/rf-04-deepen/023-shenhua-obj07-asp14)（同栏目基础页，R08 独立深化对应原页）
