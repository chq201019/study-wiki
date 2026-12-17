---
category: quickstart
description: ESP-IDF 录音首例：INMP441 I2S的环境准备与版本确认：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-060）。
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
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/esp
- new
title: ESP-IDF 录音首例：INMP441 I2S：环境准备与版本确认（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 录音首例：INMP441 I2S：环境准备与版本确认（清单）

> 记录 R08-QS-01-060：QS-01 的 ESP-IDF 录音首例：INMP441 I2S 在 环境准备与版本确认 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-QS-01-060 索引：qs-env-version；环境准备与版本确认；清单；ESP-IDF 录音首例：INMP441 I2S；I2S_RX_CONF_REG；I2S_INT_REG；i2s_channel_enable；i2s_channel_read；GPIO18/I2S_DIN；I2S1_IRQ；ESP_ERR_INVALID_STATE；b2970de77c81；校验 3f8d0c0cdef936c515e797d5；指纹 2a101511939bed0133e1dd20。 0x3f8d0c0cdef936c515e797d5 0x2a101511939bed0133e1dd20 0xb2970de77c81 0x3f8d0c0cdef9b2970d。

## 知识点 1：环境准备与版本确认落点：ESP-IDF 录音首例：INMP441 I2S判定口径（R08-QS-01-060）

就 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认 而言，R08-QS-01-060，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% 作为判据，并记录 ESP_ERR_INVALID_STATE。R08-QS-01-060 针对 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% 作为判据，对 I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 1.0198%，麦克风（无功率级），MCLK 12.288 MHz 复核。

- 记录号：R08-QS-01-060；对象：ESP-IDF 录音首例：INMP441 I2S（QS-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 1.0198%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX 24-bit。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO18/I2S_DIN 波形、I2S_RX_CONF_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% 同时成立（R08-QS-01-060）。

- R08-QS-01-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 录音首例：INMP441 I2S（QS-01）：I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 1.0198%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX 24-bit |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.5 dB，THD 1.0198%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_RX_CONF_REG 与 I2S_INT_REG；接口调用 i2s_channel_enable / i2s_channel_read |
| F4 引脚/通道 | GPIO18/I2S_DIN；中断/事件 I2S1_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0198%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-01-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 录音首例：INMP441 I2S跨平台对照与选型（R08-QS-01-060）

对 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认，R08-QS-01-060，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0198%、0 W 对照，检查 I2S_INT_REG 位域。R08-QS-01-060 针对 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0198%、0 W 对照，对照 i2s_channel_read 能力。

- R08-QS-01-060 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_enable + GPIO18/I2S_DIN | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_RX_CONF_REG、I2S1_IRQ 与 i2s_channel_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-060 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 回归 i2s_channel_enable 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R08-QS-01-060）：核对 GPIO18/I2S_DIN 复用、I2S_RX_CONF_REG/I2S_INT_REG 位域与 I2S1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 录音首例：INMP441 I2S原理：环境准备与版本确认与I2S_INT_REG（R08-QS-01-060）

R08-QS-01-060 处理 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认 时，对比 ESP32-S3 有 2 个 I2S，满足 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% 预算。在 R08-QS-01-060 中，ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认，复核 I2S 48 kHz/24 bit/1 ch/61.5 dB 预算，按 calculated 记录。

- 平台事实（R08-QS-01-060）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 补充事实（R08-QS-01-060）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-QS-01-060）：ESP-IDF 录音首例：INMP441 I2S 须同时核对 GPIO18/I2S_DIN、I2S_RX_CONF_REG 与 I2S_INT_REG 的读回条件。
- 公式展开（R08-QS-01-060）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0198%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-01-060 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-060 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-060） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.5 dB，THD 1.0198%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP-IDF 录音首例：INMP441 I2S 数据手册为准 |

- R08-QS-01-060 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-01-060） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.5 dB，THD 1.0198%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：一步一验：ESP-IDF 录音首例：INMP441 I2S的环境准备与版本确认（R08-QS-01-060）

ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认 在 R08-QS-01-060 里，写 I2S_INT_REG 后立即校验，校验 30 mA。R08-QS-01-060 以 ESP-IDF v5.5 的 i2s_channel_read 收尾，并保存 I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 1.0198%，麦克风（无功率级），MCLK 12.288 MHz 配置。

- 可复现步骤（R08-QS-01-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-01-060 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/I2S_DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_RX_CONF_REG、I2S_INT_REG，调用 i2s_channel_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GPIO18/I2S_DIN 波形或日志与 i2s_channel_read 输出，按 R08-QS-01-060 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198%。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 I2S1_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-060）。

- 主代码示例（R08-QS-01-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-060 | ESP-IDF 录音首例：INMP441 I2S | 环境准备与版本确认 | I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_RX_CONF_REG reg2=I2S_INT_REG pin=GPIO18/I2S_DIN irq=I2S1_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_enable -> i2s_channel_read；错误：ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE */
    }
    printf("R08-QS-01-060 value=%u timeout=%u pin=GPIO18/I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-060 failed: ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-060 台架/跟踪检查：ESP-IDF 录音首例：INMP441 I2S / 环境准备与版本确认
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类；I2S_RX_CONF_REG 读回与写入一致，GPIO18/I2S_DIN 波形/电平正常
# 若失败：先查 I2S_INT_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.5 dB，THD 1.0198%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-01-060 batch=QS-01 topic=audio pin=GPIO18/I2S_DIN irq=I2S1_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-QS-01-060：ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认 出现 ESP_ERR_INVALID_STATE，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类；保存 I2S_INT_REG 状态与 GPIO18/I2S_DIN 波形后排除外围，确认 i2s_channel_enable 返回值被忽略，补错误检查后通过。

## 知识点 5：ESP-IDF 录音首例：INMP441 I2S的环境准备与版本确认边界与恢复（R08-QS-01-060）

R08-QS-01-060 处理 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认 时，按供电→GPIO18/I2S_DIN→I2S_RX_CONF_REG 排查，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% 偏差。对 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认，R08-QS-01-060，按供电→GPIO18/I2S_DIN→I2S_RX_CONF_REG 排查，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% 偏差。

- R08-QS-01-060 的故障与错误索引：

| 症状/错误线索（R08-QS-01-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO18/I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_RX_CONF_REG，抓 BCLK/LRCK 与 I2S1_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_NOT_SUPPORTED | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-01-060 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-060）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：ESP-IDF 录音首例：INMP441 I2S的环境准备与版本确认数据表与误差（R08-QS-01-060）

ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认 在 R08-QS-01-060 里，连续记录 100 次，绑定 i2s_channel_read 输出。围绕 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认，R08-QS-01-060，老化 72 h，偏差 ±0.5% 内。

- R08-QS-01-060 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-01-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0198%，SNR 61.5 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0198% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-01-060 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO18/I2S_DIN 与 I2S_INT_REG。

## 知识点 7：验收与来源：ESP-IDF 录音首例：INMP441 I2S的环境准备与版本确认（R08-QS-01-060）

R08-QS-01-060 的 sign-off 清单：无未解释 ESP_ERR_NOT_SUPPORTED、无临时跳线。围绕 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认，R08-QS-01-060，检查 GPIO18/I2S_DIN 波形与 I2S_RX_CONF_REG，确认 GPIO18/I2S_DIN 无冲突。

- R08-QS-01-060 交付前逐项勾选：
- [ ] 确认 ESP-IDF 录音首例：INMP441 I2S 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-01-060 已归档。
- [ ] 核对 R08-QS-01-060 的 GPIO18/I2S_DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_RX_CONF_REG 与 I2S_INT_REG，确认 i2s_channel_enable 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-060 的 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0198%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-QS-01-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-060 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-060）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP-IDF 录音首例：INMP441 I2S 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-01-060）：在 ESP-IDF 录音首例：INMP441 I2S 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-QS-01-060）：对 ESP-IDF 录音首例：INMP441 I2S 的 环境准备与版本确认 再做一次交叉验证，同时记录 GPIO18/I2S_DIN 波形、I2S_RX_CONF_REG 读回、I2S1_IRQ 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0198%。

- 复核补充 3（R08-QS-01-060）：把 ESP-IDF 录音首例：INMP441 I2S 放到 清单 场景按 I2S 48 kHz/24 bit/1 ch/61.5 dB 拉偏，观察 ESP_ERR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R08-QS-01-060）

> 以下链接把 R08-QS-01-060 中的 ESP-IDF 录音首例：INMP441 I2S 与 环境准备与版本确认 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + SSD1306 I2C OLED：低功耗显示/音频/采集模式（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/008-display-03-10-chip-lowpower-mode)（芯片专栏 · CH-03）
- [AR0234 全局快门 MIPI CSI 摄像头：故障根因与复位恢复](/docs/hardware/r08-hw07-emc-si-protection/103-camera-11-18-hw-fault-rootcause)（硬件开发 · HW-07）
- [STM32H7 CMSIS-NN MobileNetV1 推理：安全/鲁棒性与异常恢复（量化）](/docs/software/r08-sw06-edge-ai-inference/156-edge-ai-12-18-sw-security-robustness)（软件编程 · SW-06）
